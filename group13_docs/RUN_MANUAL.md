# Run Manual - How to reproduce the runs
This manual describes how you can use the data gathering pipeline that we, group 13, have been using to gather data to answer our Research Questions.

It can only be followed if you possess a Mac or Windows device. These were the only devices our team used while doing runs.

The time runs take depends on the device you have and the settings you chose. It can range anywhere from 12 to 24 hours. We also have a short test run_plan that will take 10 minutes and allow you to see if the data gathering pipeline actually works.

Furthermore, you won't need Unity installed to do these runs. The builds we have prepared will be sufficient. We explain how to set those up.

<br>

## 1. Python version

- First you should have Python 3.10.11 installed


- You can check which version you have by executing *in Mac in Terminal*:

```
python3.10 --version
```

- Or if you have *a Windows, then in Powershell*: 

```
python --version
```
   
If you dont have the right version (3.10.11), you can go to python.org to get the right version.
   
<br>

## 2. Cloning the repository locally

Now you clone our repository locally. It contains the launcher folder.

For this you need git. If you dont have git installed, do that first.
Once that is done, open Powershell/Terminal, navigate to the spot in your computer where you wish to put the repository. 
   
Go to the repository on github:
[Github repository](https://github.com/Yassine1204/ml-agents)
  
Click on the green button named "Code", make sure you have selected "Local" in the popup. Then select "HTTPS" under the Clone header. Then copy the URL you see under the "HTTPS" header.
   
Go back to Powershell/Terminal where you navigated to the spot you wish for the local repo to be. Then type: `git clone`, and after that paste what you copied from Github. Then execute, and the repository will be on your computer afterwards.

<br>

## 3. Creating the machine.json file

Now go inside your local repository you just cloned. Find the "launcher" folder and enter it. You will find a file named: "machine.example.json". The contents of this file need to be copied into a new file named "machine.json". 

To achieve this, navigate to the launcher file in your Powershell/Terminal and execute the following:

```
cp machine.example.json machine.json
```
 
<br>

## 4. Preparing the builds

Now it's time to get the builds we use to do the training. 
you won't need Unity installed to do these runs. The builds suffice.

*Here, the Mac and Windows devices differ, so we have slightly different instructions for each.*

<br>

<details>
<summary><b>Windows Build</b></summary>
<br>

Download the "TrackA.zip" build from the release page:
[TrackA.zip download page](https://github.com/Yassine1204/ml-agents/releases/tag/builds)

Go to the TrackA.zip build on your local Windows machine. Unzip it and put it in a preferably simple location (for example the Documents folder). Go to that location, enter the TrackA folder.
Copy the path to "UnityEnvironment.exe".

Now open machine.json in the launcher folder. This is the file we just created in step 3. Find the build line. Remove the "C:/PATH/TO/YOUR/UnityEnvironment.exe" with the `""`.
Paste the path you just copied and leave the `""` that are pasted with it. 

An example of how it should look:
`"build": "C:/Users/you/Documents/TrackA/UnityEnvironment.exe"`

Now, if it is not already the case, change in that path you just pasted all the \ to /.

Make sure to update the path to `build` in machine.json if you end up changing the location of the build.
  
Now your build is ready to go.

</details>

<br>



<details>
<summary><b>Mac Build</b></summary>
<br>

Download the "TrackA.app.zip" build from the release page:
[TrackA.app.zip download page](https://github.com/Yassine1204/ml-agents/releases/tag/builds)

Go to the TrackA.app.zip build on your local Mac machine. Unzip it and put it in a preferably simple location. Go to that location. Copy the path to the .app folder.

Now open machine.json in the launcher folder. This is the file we just created in step 3. Find the build line. Remove the "C:/PATH/TO/YOUR/UnityEnvironment.exe" with the `""`.
paste the path you just copied. Make sure `""` are pasted as well. If they are not there, add them.
Now, if it is not already the case, change in that path you just pasted all the \ to /.

An example of how it should look:
`"build": "/Users/you/Documents/TrackA.app"`

Make sure to update the path to build in machine.json if you end up changing the location of the build.
  
Now your build is ready to go.

</details>

<br>

## 5. Filling in the rest of the machine.json

Now we fill in the rest of the machine.json file

machine.json is machine specific for each device. Enter the machine.json file, and fill it in: 
- **base_yaml**: keep it exactly as it is. Dont change it.
- **build**: we just filled that. keep it exactly as it is.
- **owner**: fill in your name
- **cpu_model**: Fill in the cpu model of the device you are currently working on.
- **cpu_cores**: Fill in the amount of cores your cpu has.
- **ram_gb**: Fill in the amount of RAM this computer has in GB, but just the number.
- **gpu**: Fill in the gpu this computer has. If you have multiple, write both down, while separating them by a + 

You can find the hardware specs in the following places:
- **Windows:** Search for *Task Manager*. Open the performance tab.
- **Mac:** Search for *About This Mac*

The numbers dont need quotes.

<br>

## 6. Setting up the virtual environment

Now we create the virtual environment and get all the right versions on it.

*This again differs for Mac and Windows.*





<details>
<summary><b>Windows Setup (Powershell)</b></summary>

- Open a Powershell tab.
- Use `cd` to get to the ml-agents folder you cloned locally earlier
- Then run the following commands one by one in order:

```
python -m venv venv
```

```
Set-ExecutionPolicy -Scope process -ExecutionPolicy Bypass
```

```
.\venv\Scripts\Activate.ps1
``` 


- The virtual environment now has been created and should be active. You should see a green (venv).

- First, we will check whether you have the correct Python version 3.10.11. This is for precaution. Run: 

```
python --version
```

If you don't have python version 3.10.11, go back to step 1. Otherwise, continue.


- Now we get the correct versions you need. Run the following in order one by one:

```
python -m pip install --upgrade pip
``` 

```
pip install "setuptools<70" wheel
```

```
pip install torch==2.1.1 --index-url https://download.pytorch.org/whl/cpu
```

```
pip install numpy==1.23.5 protobuf==3.19.6 onnx==1.12.0
```

```
pip install -e ./ml-agents-envs
``` 

```
pip install -e ./ml-agents
``` 


- After this, you should have all the right versions. To check, execute the following command:

```
pip list
```

- And now compare the versions you get with the version table below


- If a version is wrong, the previous `pip install` commands didn't execute correctly, and you should run them again one after another.

- This whole step 6 you only have to do once on a device that will run for the first time. After that, the only thing required to setup to do runs is:

```
Set-ExecutionPolicy -Scope process -ExecutionPolicy Bypass
``` 

```
.\venv\Scripts\Activate.ps1
``` 


- You're now setup. In step 7, we will start the real runs



</details>

<br>


<details>
<summary><b>Mac Setup (Terminal)</b></summary>


- Open the Terminal app (press Cmd + Space, type "Terminal", press Enter).
- Use `cd` to get to the ml-agents folder you cloned locally earlier.
- If the line in your terminal starts with (base), run this first:

```
conda deactivate
```

- Then run the following commands one by one in order:

```
python3.10 -m venv venv
```

```
source venv/bin/activate
```

- The virtual environment now has been created and should be active. You should see (venv) at the start of the line.

- First, we will check whether you have the correct Python version 3.10.11. This is for precaution. Run: 

```
python3.10 --version
```

If you don't have python version 3.10.11, go back to step 1. Otherwise, continue.

- Now we get the correct versions you need. Run the following in this exact order, one by one:

```
python -m pip install --upgrade pip
```

```
pip install "setuptools<70" wheel
```

```
pip install torch==2.1.1
```

```
pip install --only-binary=:all: "grpcio<=1.48.2"
```

```
pip install "numpy==1.23.5"
```

```
pip install -e ./ml-agents-envs
```

```
pip install "protobuf==3.20.3"
```

```
pip install --only-binary=:all: "onnx==1.14.1"
```

```
pip install -e ./ml-agents --no-deps
```

```
pip install attrs "cattrs>=1.1.0,<1.7" h5py huggingface_hub pyyaml Pillow
```

```
pip install --no-deps "tensorboard==2.14.1"
```

```
pip install absl-py markdown werkzeug requests tensorboard-data-server==0.7.2 "google-auth<3,>=1.6.3" "google-auth-oauthlib<1.1,>=0.5.1"
```

```
pip install "grpcio==1.47.5" "protobuf==3.20.3" "numpy==1.23.5"
```


  - Now test that everything is installed correctly. Run:

```
python -c "import torch, grpc, onnx, numpy, google.protobuf; import torch.utils.tensorboard; print('imports OK', torch.__version__, grpc.__version__, onnx.__version__, numpy.__version__)"
```

- It should print exactly this:

`imports OK 2.1.1 1.47.5 1.14.1 1.23.5`

- Red warnings about onnx, protobuf, grpcio or tensorboard are expected. You can ignore them.

- If you get "No module named 'something'", run `pip install something` (with the real name) and run the test again.

- If it prints different versions, or fails in another way, run this to see what is installed, and compare it with the Mac column of the version table below:

```
pip list | grep -E "torch|numpy|onnx|protobuf|grpcio|tensorboard"
```


- Most of the time the fix is to set grpcio, protobuf and numpy back to the right versions. Run this:

```
pip install "grpcio==1.47.5" "protobuf==3.20.3" "numpy==1.23.5"
```

- Then run the test command again:
```
python -c "import torch, grpc, onnx, numpy, google.protobuf; import torch.utils.tensorboard; print('imports OK', torch.__version__, grpc.__version__, onnx.__version__, numpy.__version__)"
```



- Now you need to unlock the Mac build. Do all of the following in the same Terminal window.

Type this, and do not press Enter yet:

```
BUILD=
```

Now drag the TrackA .app file from Finder into the Terminal window. Its path appears after `BUILD=`. Don't add quotes. Press Enter.

- Check the path:

```
ls "$BUILD"
```

It should print:

`Contents`

- Now unlock the build by running:

```
xattr -cr "$BUILD"
```

```
chmod -R +x "$BUILD/Contents/MacOS"
```

- This whole step 6 you only have to do once on a device that will run for the first time. After that, the only thing required to setup to do runs is, from the ml-agents folder:

```
source venv/bin/activate
```

- You're now setup. In step 7, we will start the real runs
</details>

<br>

**Version Table**
  
| Package | Windows | Mac (Apple Silicon) |
| --- | --- | --- |
| Python | 3.10.x | 3.10.x |
| torch | 2.1.1 (shows as 2.1.1+cpu) | 2.1.1 |
| numpy | 1.23.5 | 1.23.5 |
| protobuf | 3.19.6 | 3.20.3 |
| onnx | 1.12.0 | 1.14.1 |
| grpcio | 1.48.2 | 1.47.5 |
| tensorboard | whatever ml-agents installs | 2.14.1 |
| setuptools | below 70 | below 70 |

<br>

## 7. Getting into position and getting the run_plan

- When you are ready to start an actual run, make sure you are in the ml-agents folder, with the virtual environment activated. 

- If you closed everything after doing step 6, all you need to do is:

  


<details>
<summary><b>For Windows (Powershell)</b></summary>

```
Set-ExecutionPolicy -Scope process -ExecutionPolicy Bypass
``` 

```
.\venv\Scripts\Activate.ps1
``` 
</details>


<details>
<summary><b>For Mac (Terminal)</b></summary>

```
source venv/bin/activate
```
</details>

<br>

- Now we need to place a run_plan in the launcher folder. Those are the runs that will be executed by the data gathering pipeline.

- For this, you could:
  
1. take a run_plan you wish to reproduce from our run_plans in group13_docs/run_plans. Copy one of them, and paste them inside the launcher folder.  
  **Make sure to rename whichever run_plan you select to `run_plan` with extension CSV!!**

2. use the short test run_plan we created. You can find it in the group13_docs folder. This is if you just wish to see if the data gathering pipeline works, and want to do a short test. It will not take more then 10 minutes. Copy the test_run_plan to the launcher folder.
  **Make sure to rename `test_run_plan` to `run_plan` with extension CSV!!**
  
3. create your own CSV run_plan file. **For this, it is important that the CSV file is called exactly: `run_plan` with extension CSV.** Otherwise launch.py will not be able to find it. You can use the test_run_plan as a place to start. Make sure you have the exact same columns in your own CSV run_plan as test_run_plan has. What values these columns will contain is up for you to decide.
  
  
- **Whichever of the three options you choose, make sure that at the end, you have a CSV run_plan named exactly `run_plan` with extension CSV in your launcher folder in your local repo.**



<br>

## 8. Starting the run
  
- Now we can start to run the run_plan you put in place in step 7.

**Some important notes**:

When you start doing a run, make sure your device:
- has at least 10 GB of free disk space.
- won't be interrupted by updates or sleep mode. 
- keeps the terminal and Unity tab open the whole time.

- You can start the data gathering pipeline:


<details>
<summary><b>For Windows (Powershell)</b></summary>
  
```
python launcher\launch.py
```

- You then should see all runs listed as being ready to run. This was the dry run.

- If one run does not show as being ready to run, that most of the time means you did that run already, and you will find it in the results folder in the local repo. Make sure to remove that folder first, and then run `python launcher\launch.py` again.

- Now we start with collecting data:
```
python launcher\launch.py --run
```

- You should see a Unity logo, and then a pop up with the scene where the agents are training. In that terminal, you will get status updates of the amount of steps the run is at now and the mean group reward every 60000 steps. **Do not close the terminal**. 

- Wait until all the runs are done. You should then see something like this, but then with the run_ids of your run_plan:

`Final result: finished=['test_001', 'test_002'] skipped=[] failed=[]`

### Stopping and resuming

- To stop, press `Ctrl+C` once in the terminal and wait until it has stopped.

- To continue later, use the same run_plan. Start again with:

```
python launcher\launch.py --extend --run
```
Runs that are finished are skipped, and the stopped run continues where it was.

</details>




  
<details>
<summary><b>For Mac (Terminal)</b></summary>

```
python launcher/launch.py
```

- You then should see all runs listed as being ready to run. This was the dry run.

- If one run does not show as being ready to run, that most of the time means you did that run already, and you will find it in the results folder in the local repo. Make sure to remove that folder first, and then run `python launcher/launch.py` again.

- Now we start with collecting data:
```
caffeinate -i python launcher/launch.py --run
```

- You should see a Unity logo, and then a pop up with the scene where the agents are training. In that terminal, you will get status updates of the amount of steps the run is at now and the mean group reward every 60.000 steps. **Do not close the terminal**. 

- Wait until all the runs are done. You should then see something like this, but then with the run_ids of your run_plan:

`Final result: finished=['test_001', 'test_002'] skipped=[] failed=[]`

### Stopping and resuming

- To stop, press `Ctrl+C` once in the terminal and wait until it has stopped.

- To continue later, use the same run_plan. Start again with:

```
caffeinate -i python launcher/launch.py --extend --run
```
Runs that are finished are skipped, and the stopped run continues where it was.

</details>





<br>

## 9. Collecting the results

- Now that your batch is done, you want to get the results dataset.

- **Make sure you are still in the virtual environment that you did the runs in**, and run:

<details>
<summary><b>For Windows</b></summary>
<br>

```
python launcher\collect.py
```

</details>



<details>
<summary><b>For Mac</b></summary>
<br>

```
python launcher/collect.py
```

</details>

<br>

- After executing `collect.py`, you should see something like:
`Wrote 2 run(s) to data\group13_<yourname>.csv`

- Go over to the ml-agents/data and you will find the result dataset over there.

- And just like that, you have done your own couple of runs

  
<br>

## 10. Common problems



These show some of the problems we have encountered, and how we fixed it.

| Problem | Fix |
| --- | --- |
| Error mentioning JSON when starting | There is a typo in `machine.json`. Check the quotes and commas. Text needs quotes, but the numbers don't, and the path uses `/`. |
| Windows: torch won't load and the error says "Application Control policy has blocked this file" | Smart App Control is blocking it. Turn it off in Windows Security → App & browser control → Smart App Control. **This can't be undone afterwards**, so only do it if you accept that. |
| `pip install -e` says "neither setup.py nor pyproject.toml found" | You are in the wrong folder. Use `cd` to go to the ml-agents folder first (the one that contains `ml-agents-envs`). |
| A run is skipped as "already exists / done", but it actually crashed | Delete `results/<run_id>` and `logs/<run_id>.log`, then start again with `--run` (without `--extend`). Only do this if you don't need that run's data. |