import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy as sp
import time

A = np.array([
    [2.0, 1.0], #[2.0, 1.0]
    [1.0, 3.0]  #[1.0, 3.0]
])

print(A * A) #Nhân từng phàn tử
print(A @ A) #Nhân ma trận