# Run Manual - How to reproduce the runs
This manual describes how you can use the data gathering pipeline that we, group 13, have been using to gather data to answer our Research Questions.

It can only be followed if you possess a Mac or Windows device. These were the only devices our team used while doing runs.

<br>
<br> 

1. **Python version**

  First you should have Python 3.10.11 installed

  You can check which version you have by doing: 
   ```
   python --version
   ```
  If you dont have the right version, you can go to python.org to get the right version.
   

<br>
<br> 

2. **Cloning the repository locally**

  Now you clone our repository locally. It contains the launcher folder.

  For this you need git. If you dont have git installed, do that first.
  Once that is done, open powershell, navigate to the spot in your computer where you wish to put the repository. 
   
  Go to the repository on github, click on the green button named "Code", make sure you have selected "Local" in the popup. Then select "HTTPS" under the Clone header. Then copy the URL you see under the "HTTPS" header.
   
  Go back to to powershell where you navigated to the spot you wish for the local repo to be. Then type: `git clone`, and after that paste what you copied from Github. Then execute,and the repository will be on your computer afterwards.

<br>
<br> 

3. **Creating the machine.json file**

  Now go inside your local repository you just cloned. Find the "launcher" folder and enter it. You will find a file named: "machine.example.json". The contents of this file need to be copied into a new file named "machine.json". 
  To achieve this, navigate to the launcher file in your powershell terminal and execute the following:
  ```
  cp machine.example.json machine.json
  ```
  ```
  rm machine.example.json
  ```

<br>
<br> 
  
4. **Preparing the builds**

  Now it's time to get the builds we use to do the training. 
  *Here, the Mac and Windows devices differ, so we have slighty different instructions for each.*

  

  **Windows:**
  Download the "TrackA.zip" build from the release page:
  [https://github.com/Yassine1204/ml-agents/releases/tag/builds]

  Go to the TrackA.zip build on your local Windows machine. Unzip it and put it in a preferably simple location (for example the Documents folder). Go to that location, enter the TrackA folder.
  Copy the path to "UnityEnvironment.exe".

  Now open machine.json in the launcher folder. This is the file we just created in step 3. Find the build line. Remove the C:/PATH/TO/YOUR/UnityEnvironment.exe. Leave the "".
  paste the path you just copied in between those "". 
  Now, if it is not already the case, change in that path you just pasted all the \ to /.

  Make sure to update the path to build in machine.json if you end up changing the location of the build.
  
  Now your build is ready to go.

  ---


  **Mac:**
  Download the "TrackA.app.zip" build from the release page:
  [https://github.com/Yassine1204/ml-agents/releases/tag/builds]

  Go to the TrackA.app.zip build on your local Mac machine. Unzip it and put it in a preferably simple location. Go to that location. Copy the path to the .app folder.

  Now open machine.json in the launcher folder. This is the file we just created in step 3. Find the build line. Remove the C:/PATH/TO/YOUR/UnityEnvironment.exe. Leave the "".
  paste the path you just copied in between those "". 
  Now, if it is not already the case, change in that path you just pasted all the \ to /.

  Make sure to update the path to build in machine.json if you end up changing the location of the build.
  
  Now your build is ready to go.

<br>
<br> 
  
5. **Filling in the rest of the machine.json**

  Now we fill in the rest of the machine.json file

  machine.json is machine specific for each device. Enter the machine.json file, and fill it in:
  - **base_yaml**: keep it exactly as it is. Dont change it.
  - **build**: we just filled that. keep it exactly as it is.
  - **owner**: fill in your name
  - **cpu_model**: Fill in the cpu model of the device you are currently working on.
  - **cpu_cores**: Fill in the amount of cores your cpu has.
  - **ram_gb**: Fill in the amount of RAM this computer has in GB, but just the number.
  - **gpu**: Fill in the gpu this computer has. If you have multiple, write both down, while separating them by a + 

<br>
<br>

6. **Setting up the virutal environment**

  Now we create the virtual environment and get all the right versions on it.

  *This again differs for Mac and Windows.*

  

  **Windows:**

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

  - And now compare the versions you get with the table below:

  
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

  - If a version is wrong, the previous `pip install` commands didn't execute correctly, and you should run them again one after another.

  - This whole step 6 you only have to do once on a device that will run for the first time. After that, the only thing required to setup to do runs is:

  ```
  Set-ExecutionPolicy -Scope process -ExecutionPolicy Bypass
  ``` 

  ```
  .\venv\Scripts\Activate.ps1
  ``` 

  
  - In step 7, we will start the real runs
  
  ---
 

  **Mac:**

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

  - If it prints different versions, or fails in another way, run this to see what is installed, and compare it with the Mac column of the table above:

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

  - In step 7, we will start the real runs

<br>
<br> 

  7. **Doing an actual run**



  



 



  When you start doing a run, make sure your laptop:
  - has at least 10 GB of free disk space.
  - won't be interrupted by updates or sleep mode. 
  - keeps the terminal and Unity tab open the whole time.



 


 
