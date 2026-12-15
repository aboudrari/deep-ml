import numpy as np

def nag_optimizer(parameter, grad_fn, velocity, learning_rate=0.01, momentum=0.9):
   
    theta = parameter - momentum * velocity
    new_velocity = momentum * velocity + learning_rate * grad_fn(theta)
    new_theta = parameter - new_velocity




    return np.round(new_theta, 5), np.round(new_velocity, 5)