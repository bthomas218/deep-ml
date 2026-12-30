import numpy as np

def settle(rule, start):
    # rule: 2x2 (a numpy array); next year's pond is rule @ pond, a pond being [tadpoles, frogs]
    # start: this year's [tadpoles, frogs] (a numpy array)
    # return mix, growth: the [tadpole share, frog share] it settles on (adding to 1), and its growth per year
    mix = start / np.sum(start)
    growth = 0.0
    
    while True:
        next_pond = rule @ mix
        growth = np.sum(next_pond)
        new_mix = next_pond / growth
        
        if np.allclose(mix, new_mix, rtol=1e-12, atol=1e-12):
            return new_mix, growth
            
        mix = new_mix

