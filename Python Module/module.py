#importing a module 

import math
print(math.sqrt(16))

#import specific items
from math import sqrt,pow

print(sqrt(25))
print(pow(2,3)) #pow(base, exponent)

#Using an Alias
import math as m
print(m.pi)

import numpy as np
import pandas as pd

#import everything not recommended
from math import *

#module search path (sys.path)

import sys
print(sys.path)

#python searchs module in current directory, standard librry, installed packages.

#STANDARD LIBRARY MODULES
#math
import math
math.sqrt(16)
math.factorial(5)

#random
import random
random.randint(1,6) #randint - random integer - it gives you a random whole number between 2 values

#datetime
from datetime import datetime #imports the datetime class from th datetime module
datetime.now() #gets current date and time 

#os
import os
os.getcwd() #Get Current Working Directory

#sys
import sys
sys.exit()








