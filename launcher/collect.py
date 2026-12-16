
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
ARENA = "original"  #The bigger fields are done manually

THRESHOLD_TAG = "Custom/BlocksScoredFraction"
THRESHOLD_VALUE = 0.5  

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
    "run_id", "num_agents", "trainer_type", "learning_rate", "batch_size", "buffer_size",
    "hidden_units", "num_layers", "gamma", "max_steps", "cpu_model", "cpu_cores", "ram_gb",
    "gpu", "steps_completed", "wall_clock_time_min", "final_mean_reward",
    "steps_to_threshold", "cooperation_metric",
    "seed", "arena", "blocks_scored_fraction", "success_rate", "episode_steps",
    "contact_fraction", "exceptions",
]
NA = "NA"


def read_run_ids(path): #This returns a list of names of the runs. Read directly from the run_plan
    with open(path, newline="") as f:
        return [row["run_id"] for row in csv.DictReader(f, skipinitialspace=True)]










def count_exceptions(run_id):
    log = LOGS_DIR / f"{run_id}.log" #Location to specific file of this run that tracks exceptions. 

    if not log.exists():
        return NA  #This is what we write if no exceptions. 
    with open(log, errors="replace") as f:  #errors=replace prevents an error here. It swaps the stuff that doesnt form a valid character with a place holder so the show can keep going
        return sum(1 for line in f if re.search("Exception", line)) #This counts the amount of lines that mention exception and returns that





def collect_run(run_id, hardware):
    run_dir = RESULTS_DIR / run_id   #This is the path to the folder where you need to look for data collection because after the run,, it comes there
    if not run_dir.exists():
        return None, "no results folder"   #two variab

    #Just a couple more paths stored to make it easier to do checks 
    config_file = run_dir / "configuration.yaml"
    status_file = run_dir / "run_logs" / "training_status.json"
    if not (config_file.exists() and status_file.exists()):
        return None, "Something went wrong. Run probably did not finish because files are missing in the results folder"


    with open(config_file) as f:
        cfg = yaml.safe_load(f) #turns into python dictionary
    b = cfg["behaviors"][BEHAVIOR] #So we can read max_steps of settings file

    with open(status_file) as f:
        status = json.load(f)
    try:
        steps_completed = status[BEHAVIOR]["final_checkpoint"]["steps"]
    except KeyError:
        return None, "run did not finish"
    if steps_completed < b["max_steps"]:
        return None, f"stopped early at {steps_completed} of {b['max_steps']} steps" #Doesnt collect if run hasn't reached max_steps yet.



    #ea is reader of Tensorboard files 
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













    def last(tag):
        return ea.Scalars(tag)[-1].value if tag in available else None

    steps_to_threshold = NA
    if THRESHOLD_TAG in available:
        for point in ea.Scalars(THRESHOLD_TAG):
            if point.value >= THRESHOLD_VALUE:
                steps_to_threshold = point.step
                break

    num_agents = last("Custom/NumAgents")
    row = {
        "run_id": run_id,
        "num_agents": NA if num_agents is None else int(round(num_agents)),
        "trainer_type": b["trainer_type"],
        "learning_rate": b["hyperparameters"]["learning_rate"],
        "batch_size": b["hyperparameters"]["batch_size"],
        "buffer_size": b["hyperparameters"]["buffer_size"],
        "hidden_units": b["network_settings"]["hidden_units"],
        "num_layers": b["network_settings"]["num_layers"],
        "gamma": b["reward_signals"]["extrinsic"]["gamma"],
        "max_steps": b["max_steps"],
        "steps_completed": steps_completed,
        "wall_clock_time_min": round(wall_min, 1),
        "steps_to_threshold": steps_to_threshold,
        "seed": cfg["env_settings"]["seed"],
        "arena": ARENA,
        "exceptions": count_exceptions(run_id),
    }
    for column, tag in CURVES.items():
        value = last(tag)
        row[column] = NA if value is None else round(value, 4)
    row.update(hardware)
    return row, None   #Everything is good and we continue




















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
