# clifford-attractors
A collection of experiments I conducted with Clifford Attractors

## Gallery
![01](./cliffords/cliff0.png)
![02](./cliffords/cliff1.png)
![03](./cliffords/cliff2.png)
![04](./cliffords/cliff3.png)
![05](./cliffords/cliff4.png)
Generated with cliffords.py
## The Clifford Attractor
xn+1 = sin(a yn) + c cos(a xn)
yn+1 = sin(b xn) + d cos(b yn)

The Clifford Attractor is a parametric function which takes any coordinate pair and grows around those coordinates (hence its classification as an attractor). It has four independent variables which solutions are dependent on: a, b, c, and d. In all the files found within the folder above, there is some kind of manipulation of these variables occurring by which different solutions are found. I cannot speak on the dynamics of the Clifford Attractor with confidence, so I've attached an apt explanation [here](https://blbadger.github.io/clifford-attractor.html)
## Experiments
### clifford.py
Generates a gif wherein each frame is one solution set for symmetrically increased variables a, b, c, and d.
### cliffords.py
Generates solution sets for a random a, b, c, and d value that passes a spatial occupancy threshold (filtering out images where not much is going on visually)
### clifford_sound.py
solanizes the same incremented solution sets rendered as a gif in clifford.py by converting each solution set to a spectrogram before compiling and normalizing them.

## Conclusions
This is not any kind of formal experiment as it is simply me toying around with these functions after being bored one night and exploring means of generating visual and auditory phenomena with them to perhaps gain a better understanding. If anything, it speaks to the infinite dimensions one can interpret a mathematical object through.

The same methods I used for this project can be replicated with other functions.
