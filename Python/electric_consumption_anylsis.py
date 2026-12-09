'''
1. Problem statement
Maan lo ek building mein 4 rooms hain aur 7 days ka electricity consumption record kiya gaya hai.

Living Room
Bedroom
Kitchen
Office
'''

import numpy as np

room=np.array(["Living Room","Bedroom","Kitchen","Office"])

consumption = np.array([
    [5, 6, 7, 5, 8, 6, 9],
    [3, 4, 3, 5, 4, 6, 5],
    [7, 8, 6, 9, 8, 10, 9],
    [4, 5, 6, 5, 7, 6, 8]
])

price_per_unit=8

# Total electricity consumption per room
total_electricity=np.sum(consumption,axis=1)
print("Total electricity consumption per room : ",total_electricity)

# Average electricity consumption per room
avg_consumption=np.mean(consumption,axis=1)
print("Average electricity consumption per room : ",avg_consumption)

# Maximum electricity consumption
print("Maximum electricity consumption : ",np.max(consumption))

# Which room consumes the most electricity?
total=np.sum(consumption,axis=1)
max_index=np.argmax(total)
print("Which room consumes the most electricity? : ",room[max_index])

# Calculate electricity bill
total_units = np.sum(consumption)

bill = total_units * price_per_unit

print("Total Units:", total_units)
print("Electricity Bill:", bill)