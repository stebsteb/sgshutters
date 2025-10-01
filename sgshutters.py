from matplotlib import pyplot as plt
import numpy as np

def lin_random(size, a=0, b=1):
    # return a numpy array of random numbers between a and b
    x = np.random.rand(size)
    x = x * (b-a)
    x = x+a
    return x

def random_plusorminus1(size):
    # return a numpy array of values either 1 or -1 with 50% chance
    x = np.random.rand(size)
    x = np.greater_equal(x, 0.5)
    x = (2*x)-1 # convert from (1 or 0) to (1 or -1)
    return x

def angle_to_open(rad_angle):
    # convert from an angle to the fraction of the shutter that is open
    # will work with np arrays
    f = 2* (np.cos(rad_angle/2))**2 
    return f/2

def angle_to_closed(rad_angle):
    # convert from an angle to the fraction of the shutter that is closed
    # this should be equal to 1-angle_to_open(rad_angle)
    f = 2* (np.sin(rad_angle/2))**2 
    return f/2

def hit_or_miss(angle, value):
    # given a shutter angle and a bullet "value" representing its trajectory,
    # return a value to represent whether the bullet passes the shutter or not.
    # will work with np array inputs
    f = angle_to_closed(angle)
    bpass = (2*np.greater_equal(value, f)) - 1
    return bpass # 1=pass, -1=no_pass 

def do_experiment(size, phi1, phi2):
    # for angles phi1 and phi2, 
    # repeat the correlation experiment multiple times eual to "size".
    pos1 = lin_random(size) # get trajectories for bullet 1
    pos2 = lin_random(size) # get trajectories for bullet 2
    colours1 = random_plusorminus1(size) # decide colours of bullets
    colours2 = - colours1    # colours must be opposites in each experiment

    result1 = hit_or_miss(phi1, pos1) * colours1 # evaluate the results for shutter 1
    result2 = hit_or_miss(phi2, pos2) * colours2  # evaluate the results for shutter 2
    return result1, result2

def correlation(r1, r2):
    # corelation function for multiple pairs of results
    return np.average(r1*r2)
    
def run(size, phi1, phi2, v=1):
    r1, r2 = do_experiment(size, phi1, phi2)
    c = correlation(r1, r2)
    if v==1:
        print(f"For sample size {size} and angles {phi1} and {phi2}:\nThe correlation is {c}")
    return c

def classical_prediction(phi1, phi2):
    return -np.cos(phi1)*np.cos(phi2)
        
def barry_prediction(phi1, phi2):
    return -np.cos(phi1-phi2) # which is identical to -cos(phi2-phi) due to the symmetry of the cosine function

def run_and_plot(phi1_val, size = 999, phi2_num= 20):
    # plot the results for a range of all phi2 for a specific phi1
    # then compare with the different predictions
    phi2_vals = np.linspace(0, np.pi, phi2_num)
    this_correlation = [run(size, phi1_val, p, v=0) for p in phi2_vals]
    s = [classical_prediction(phi1_val, p) for p in phi2_vals]
    b = [barry_prediction(phi1_val, p) for p in phi2_vals]
    
    fig, ax = plt.subplots()
    ax.plot(phi2_vals, this_correlation, label="simulation")
    ax.plot(phi2_vals, s, label="-cos(p1)cos(p2)")
    ax.plot(phi2_vals, b, label="-cos(p1-p2)")
    ax.set(xlabel="p2")
    ax.set_title(f"Correlation function with p1 = {phi1_val} radians\n {size} samples at each point" )
    ax.legend()
    plt.show()
    
# 3757564a3cfb164718ef03ddb7a90934 