
import csv
import json
import re
import sys
from pathlib import Path

import yaml
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator

PLAN_FILE = "launcher/run_plan.csv"  #Path to run_plan from within the ml-agents fix numpy 21 branch
MACHINE_FILE = "launcher/machine.json"
RESULTS_DIR = Path("results")
LOGS_DIR = Path("logs")
BEHAVIOR = "PushBlockCollab"

#For RQ2 - blocks scored
THRESHOLD_TAG = "Custom/BlocksScoredFraction"
THRESHOLD_VALUE = 0.5  #at least half of the blocks in the goal

#For RQ2 - success
SOLVED_TAG = "Custom/Success"
SOLVED_VALUE = 0.5
SMOOTH_WINDOW = 300000 
SUSTAIN_STEPS = 1000000 #has to stay for at least 1M above success_rate of 0.5 (SOLVED_LEVEL)

#To be able to check how the runs are progressing
CHECKPOINT_STEPS = [1000000, 2000000, 3000000, 4000000, 5000000, 6000000, 7000000, 8000000, 9000000, 10000000]
CHECKPOINT_TAGS = { #which graphs in tensorboard to read for checkpoints
    "reward": "Environment/Group Cumulative Reward",
    "blocks": "Custom/BlocksScoredFraction",
    "success": "Custom/Success"
}
CHECKPOINT_WINDOW = 500000 #This is to smooth the noise, because reading one specific spot will be noisy. So we take the average from 500k steps before


CURVES = { #This here shows us which graph in the tensorboard to read the output variable off from. It will just look at the last value and put that in the dataset
    "final_mean_reward": "Environment/Group Cumulative Reward",
    "cooperation_metric": "Custom/CooperationFraction",
    "blocks_scored_fraction": "Custom/BlocksScoredFraction",
    "success_rate": "Custom/Success",
    "episode_steps": "Custom/EpisodeSteps",
    "contact_fraction": "Custom/ContactFraction",
}

COLUMNS = [ #All the columns of the dataset listed here
    "run_id", "learning_rate", "batch_size",
    "hidden_units", "num_layers", "cpu_model", "cpu_cores", "ram_gb",
    "gpu", "final_mean_reward",
    "steps_to_threshold", "cooperation_metric",
    "seed", "blocks_scored_fraction", "success_rate", "episode_steps",
    "contact_fraction", "reward_1M", "reward_2M", "reward_3M", "reward_4M", "reward_5M",
    "reward_6M", "reward_7M", "reward_8M", "reward_9M", "reward_10M",
    "blocks_1M", "blocks_2M", "blocks_3M", "blocks_4M", "blocks_5M",
    "blocks_6M", "blocks_7M", "blocks_8M", "blocks_9M", "blocks_10M",
    "success_1M", "success_2M", "success_3M", "success_4M", "success_5M",
    "success_6M", "success_7M", "success_8M", "success_9M", "success_10M", "steps_to_solved", "solved"
]


NA = "NA"


def read_run_ids(path): #This returns a list of names of the runs. Read directly from the run_plan
    with open(path, newline="") as f:
        return [row["run_id"] for row in csv.DictReader(f, skipinitialspace=True)]



def sustained_crossing(points, solved_value): #points is whole success graph. solved_value is what you need to get above and stay above for 1M at least and until the end to be considered a solved run
    #the smooth graph will be stored in these two. It is done to combat noise/bad luck, since we have strict rules
    smooth_steps = [] 
    smooth_values = [] #stores the average of current point and 5 previous ones


    for point in points: #points of graph, one at a time
        step = point[0] #0 spot has the step. 1 spot has the value
        window = [] #holds values from last 300 000 steps which we will take average from

        for other in points:
            if step - SMOOTH_WINDOW < other[0] <= step: #takes all points that are 300 000 steps or less behind it. 
                window.append(other[1]) 
        
        smooth_steps.append(step)
        average = sum(window)/len(window) #calculate average
        smooth_values.append(average) #add the average

    start = 0 #keeps track of how many steps that are not above solved_value
    #start shoudl sit at last time line smoothed line is below 0.5

    for i in range(len(smooth_values)): #loops through all values, and determines from what point the line stays above 0.5, or not at all if start gets the final position
        if smooth_values[i] < solved_value:
            start = i + 1

    
    #Evaluating: does it get above 0.5, and if yes, does it stay there for at at least 1M steps?
    if start >= len(smooth_values): #this means the smoothed line doesnt get above 0.5 at all
        return None

    if smooth_steps[-1] - smooth_steps[start] < SUSTAIN_STEPS: #this means the line didn't stay above 0.5 for at least 1M
        return None

    return smooth_steps[start] #returns first point where we get above 0.5, stay there at least 1M steps and until the end. If no point, then NA






def collect_run(run_id, hardware):
    run_dir = RESULTS_DIR / run_id   #This is the path to the folder where you need to look for data collection because after the run,, it comes there
    if not run_dir.exists():
        return None, "no results folder"   #two variables returned

    #Just a couple more paths stored to make it easier to do checks 
    config_file = run_dir / "configuration.yaml"
    status_file = run_dir / "run_logs" / "training_status.json"

    if not (config_file.exists() and status_file.exists()):
        return None, "Something went wrong. Run probably did not finish because files are missing in the results folder"


    with open(config_file) as f:
        cfg = yaml.safe_load(f) #turns settings file into python dictionary
    b = cfg["behaviors"][BEHAVIOR] #So we can settings file and take stuff out

    with open(status_file) as f:
        status = json.load(f)
    try:
        steps_completed = status[BEHAVIOR]["final_checkpoint"]["steps"]
    except KeyError:
        return None, "run did not finish"
    if steps_completed < b["max_steps"]:
        return None, f"stopped early at {steps_completed} of {b['max_steps']} steps" #Doesnt collect if run hasn't reached max_steps yet.



    #ea is reader of Tensorboard files. Setting it up 
    ea = EventAccumulator(str(run_dir / BEHAVIOR), size_guidance={"scalars": 0}) #size_guidance just says keep every point and dont thin the graphs out 
    ea.Reload() #actual reading
    available = ea.Tags()["scalars"] #list of graph names avalaible in tensorboard

    #Takes the average when calculating checkpoint because a single point is noisy
    def average_before(tag, step): #tag is the graph in tensorboard. step is what step we want to read from in the graph
        if tag not in available:
            return None

        values = [] #list of the values of each point. We will add this all up, and divide by the total amount of points

        for p in ea.Scalars(tag): #loops through each point in the specific graph tag in tensorboard
            if step - CHECKPOINT_WINDOW < p.step <= step: #Make sure it is within window
                values.append(p.value)

        if not values: #If list is empty
            return None

        #Now we return the average:
        count = len(values)
        total = sum(values)
        return total/count







    def last(tag): #tag = graph name
        if tag not in available:
            return None #run doesn't have that graph
        
        return ea.Scalars(tag)[-1].value #graph exists, here are all the points, oldest first, and [-1] gives us the latest. 
        
        

    steps_to_threshold = NA
    if THRESHOLD_TAG in available:
        for point in ea.Scalars(THRESHOLD_TAG): #threshold_tag is the graph in tensorboard from which we determine whether threshold reached
            if point.value >= THRESHOLD_VALUE: #checks if went over threshold
                steps_to_threshold = point.step #sets steps_to_threshold
                break


    #This next part brings solved and steps_to_solved into the fold by calling sustained_crossing and letting it do its work
    steps_to_solved = NA
    solved = NA

    if SOLVED_TAG in available:
        points = []

        for p in ea.Scalars(SOLVED_TAG): #take points to put them
            points.append((p.step, p.value))

        crossing = sustained_crossing(points, SOLVED_VALUE)

        if crossing is None:
            steps_to_solved = NA
            solved = 0
        else:
            steps_to_solved = crossing
            solved = 1

    
    row = {
        "run_id": run_id,
        "learning_rate": b["hyperparameters"]["learning_rate"],
        "batch_size": b["hyperparameters"]["batch_size"],
        "hidden_units": b["network_settings"]["hidden_units"],
        "num_layers": b["network_settings"]["num_layers"],
        "steps_to_threshold": steps_to_threshold,
        "seed": cfg["env_settings"]["seed"],
        "solved": solved,
        "steps_to_solved": steps_to_solved
    }


    #This next part adds the output variables, checkpoints, and hardware to the row
    for column, tag in CURVES.items(): #column is name, tag is from which graph in tensorboard you read the value of the column
        value = last(tag) #value holds last value, retrieved by function last

        if value is None:
            row[column] = NA
        else: row[column] = round(value, 4) #adds it to row dictionary

    for column, tag in CHECKPOINT_TAGS.items(): #Looping through each thing we want checkpoints of
        for step in CHECKPOINT_STEPS: #Looping through each checkpoint, 1 to 10
            value = average_before(tag, step) #We dont take a single point because of noise. We want better insight. So average of previous 500 000 steps
            if value is None:
                row[f"{column}_{step//1000000}M"] = NA
            else:
                row[f"{column}_{step//1000000}M"] = round(value, 4) #round to 4 decimals
    
    
    row.update(hardware) #add hardware to row for complete picture

    return row, None   














def main():
    with open(MACHINE_FILE) as f:
        machine = json.load(f)
    owner = machine.get("owner", "unknown")
    hardware = {key: machine.get(key, NA) for key in ("cpu_model", "cpu_cores", "ram_gb", "gpu")} #Here we take the hardware specificatoins and store them under hardware
    if NA in hardware.values():
        print(f"Bro, fill in your cpu_model, cpu_cores, ram_gb and gpu in {MACHINE_FILE}.\n")

    rows, skipped = [], []
    for run_id in read_run_ids(PLAN_FILE): #Now goes by run one by one and does the job of collecting info, and then letting you knw. 
        row, reason = collect_run(run_id, hardware)
        if row: #if collect_run sensed problem, this will be ran and it will show you
            rows.append(row)
        else:
            skipped.append((run_id, reason))








    out_path = Path("data") / f"group13_{owner}.csv" #When you run the collector, it stores the file in the data folder
    out_path.parent.mkdir(parents=True, exist_ok=True) #Here it makes the data directory, and if it already exists, it doesn't
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} run(s) to {out_path}")
    for run_id, reason in skipped:
        print(f"  not included: {run_id}: {reason}")


if __name__ == "__main__":
    main()
