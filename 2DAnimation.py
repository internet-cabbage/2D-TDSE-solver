#Hello

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


'''
The wave is represented as a seris of discrete values in an N by N array.
The initial wavefunction is just the values of the wave at each position in the array.
'''
# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# Numerical approximation parameters
# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-

tNum = 100 # Number of time steps
xNum = 1001 # Number of grid points on x axis
yNum = 1001 # Number of grid points on y axis
dt = 0.1 # Time step

L = 8 #Width of well

dx = L/(xNum-1)
dy = L/(yNum-1)



# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# Initial wave parameters
# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-

x0 = L/5
y0 = L/2
sigma = 0.5

# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# Slit parameters
# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-

barrierWidth = 1
barrierPosition = L * 0.8 # Position of left edge of barrier
slitSeparation = 0.8
slitWidth = 0.2

# Potential initialisation
wallPotential = 1000
potential = np.zeros((yNum, xNum), complex)

# Converting physical position to grid index
barrierCol = barrierPosition // dx


edge1 = int((L - slitSeparation)/2)
edge4 = int(edge1 + slitSeparation)

edge2 = int(edge1 + slitWidth)
edge3 = int(edge1 + slitSeparation - slitSeparation)

# Populating the potential array with the potential values

def produceNSlits(N, width, gap, position, V0):
    potential = np.zeros((yNum, xNum), complex)

    # Width of the barrier in the X-direction

    barrierStart = int(position / dx)
    barrierEnd = int((position + width) / dx)

    # Fill the whole barrier with potential
    
    potential[:, barrierStart:barrierEnd] = V0 # First index says to assign potential to all y values, and the second index only assigns the potential to the barrier in the x axis

    # Convert the width of the slit to the number of grid rows it occupies

    slitWidthRows = int(slitWidth / dy)
    slitGapRows = int(gap / dy)

    totalHeight = N * slitWidthRows + (N-1) * slitGapRows

    # This calculates the y value to start generating the slits below
    yStart = int((yNum - totalHeight) / 2)

    for i in range(N):
        start = yStart + i * (slitWidthRows + slitGapRows)
        end = start + slitWidthRows
        if start >= 0 and end <= yNum:
            potential[start:end, barrierStart:barrierEnd] = 0.0





# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# Crank Nicolson implementation
# -+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
'''
In order to solve the wavefunction, I am setting the wavefunctioon to zero at the boundary.
Therefore the matrix doesnt need to compute the wavefunction values at the boundary, as they will allways be zero.

The total number of grid points being considered will be called NActual

Another simplification is that the wavefunction at each position (N-2 by N-2 grid) is stacked on top of each other
to obtain this massive 1D vertical matrix, that is then multiplied by the other matrix.

So we invent a new index that keeps track of them. Which we will call K.
'''

NActual = (xNum-2) * (yNum - 2)



A = np.zeros((NActual, NActual), complex)
M = np.zeros((NActual, NActual), complex)

for k in range(NActual):
    pass


def initialWave(x,y,x0,y0):
    return 1



