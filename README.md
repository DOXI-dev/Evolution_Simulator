# Evolution Simulator
> Watch creatures evolve in their environment.

<img src="Evo_start.png" width="300" alt="Simulation at start"> 
<img src="Evo_end.png" width="300" alt="Simulation later on">

## Get started
### Download and run

```bash
git clone https://github.com/DOXI-dev/Evolution_Simulator.git
cd Evolution_Simulator
pip3 install -r requirements.txt
python3 main.py
```

### Some basic parameters
```
Initial Population: Set the initial population (type: int)
Initial Food: Set the initial food (type: int)
Food Spawn Rate: Regulate how much food spawns per frame (type: float)
Food Energy: Set how much energy food gives (type: int)
Initial Energy: Set the initial energy of a creature (type: int)
Mutation Chance: Set the mutation chance of a creature (type: float)
Initial Speed: Set the initial speed of a creature (type: float)
Initial Visibility: Set the initial visibility radius size of a creature (type: int)
Initial Size: Set the initial radius of a creature (type: int)
Initial Lifespan: Set the lifespan of a creature in frames (type: int)
Reproduce Threshold: Set the amount of energy required to reproduce (type: int)
Reproduce Cost: Set the energy spent when reproducing (type: int)
```
<img src="Evo_menu.png" width="500" alt="Simulation menu">

### Some indicators
* The **color** shifts from **blue** to **red** as speed increases.
* The **visibility circle** shows each creature's visibility radius.

### Read graphs
Matplotlib graphs are generated at the end of the simulation (by clicking the close button):

<img src="Evo_graph.png" width="500" alt="Graphs">

### Want to go further?
Open the `main.py` file and change the parameters at the top of it. 

## Notes
Inspired by Minutelabs' and Primer's evolution simulator: https://labs.minutelabs.io/evolution-simulator/#/s/2/about

Wanted to make it more customizable and precise.

I started this project a while ago and wanted to complete and share it, so there are two different writing styles in the file, sorry :)
