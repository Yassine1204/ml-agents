# AIML - Group 13 - Project 2-1
Predicting the outcomes of multi-agent reinforcement learning training runs (Unity ML-Agents, POCA) from hyperparameters and hardware.

**What the project is about:**
Cooperating agents learn to push a block to a goal. We trained many runs with different settings on different computers, and we use the data to predict how a run ends.

**Team:**
- Michael Ioannou
- Callum Mc Kechnie
- Fiebe Posma
- Vy Nguyen
- Liviu Cristian Sima
- Yassine Moutarazak


**Research Questions**:
1. How accurately can machine learning models predict the outcomes of deep reinforcement learning algorithms in multi-agent settings, based on their hyperparameters and hardware?

   *Answered by training prediction models and testing them on settings they have never seen.*
  
2. Within a training budget of 10 million steps and across our tested hyperparameter ranges, how many steps do cooperating agents need to consistently push the block to the goal, and what share of runs never reach that point?

   *Answered by counting steps and unsolved runs, then testing whether a model can predict which runs solve and how fast.*

3. How much of the variation in training outcomes between runs with identical hyperparameters is explained by the random seed, compared with the variation caused by the hyperparameters themselves?

   *Answered by comparing the spread between repeats with the spread between settings, and checking how close the prediction model gets to that noise limit.*




**Relevant folders made or edited by Group 13**


- launcher/:
This folder was made completely by us. It contains the data gathering pipeline we constructed during phase 2.
Through launch.py, we are able to run a whole run_plan without attending to it, and when finished, collect all the desired columns for each run by executing collect.py.
Machine specific data is extracted by collect.py from machine.json.


- group13_docs/:
This folder was made completely by us. It contains all the relevant documentation. We have separated it from the docs folder to make it easier to see what was made by us, group 13. It contains the run plans we executed, the results that came back, a manual explaining how to do the runs, and more.


- Project/:
This folder was edited by us. We modified the existing PushBlockCollab environment to log extra metrics (success rate, blocks scored fraction) to TensorBoard.


- Analysis/:


**Relation to the original repository:**
This repository is a fork of DennisSoemers/ml-agents, the course's Unity ML-Agents repository. Everything else is the original code, apart from small edits (for example .gitignore).

**How to use the data gathering pipeline:** 
see [The Run Manual](https://github.com/Yassine1204/ml-agents/blob/Main/group13_docs/RUN_MANUAL.md)
