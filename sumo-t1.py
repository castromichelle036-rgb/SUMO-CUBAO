import os
import sys

if 'SUMO_HOME' in os.environ:
    sys.path.append(os.path.join(os.environ['SUMO_HOME'], 'tools'))
else:
    sys.exit("Set SUMO_HOME first")

import traci
import sumolib

# 1. Write the route file
with open("pedestrians.rou.xml", "w") as f:
    f.write('''<?xml version="1.0"?>
<routes>
    <vType id="ped" vClass="pedestrian" maxSpeed="1.4"/>
    <person id="walker1" type="ped" depart="0">
        <walk edges="780157093#1 1454596535#1"/>
    </person>
</routes>''')

# 1289412181#1
# 2. Write the config file
with open("pedestrians.sumocfg", "w") as f:
    f.write('''<?xml version="1.0"?>
<configuration>
    <input>
        <net-file value="map.net.xml"/>
        <route-files value="pedestrians.rou.xml"/>
    </input>
    <time>
        <begin value="0"/>
        <end value="3600"/>
    </time>
</configuration>''')

# 3. Start the GUI and run
sumo_binary = sumolib.checkBinary("sumo-gui")
traci.start([sumo_binary, "-c", "pedestrians.sumocfg", "--start"])

step = 0
while traci.simulation.getMinExpectedNumber() > 0:
    traci.simulationStep()
    step += 1
    if step % 10 == 0:
        for pid in traci.person.getIDList():
            print(f"{pid} on {traci.person.getEdge(pid)} "
                  f"speed={traci.person.getSpeed(pid):.2f}")

traci.close()