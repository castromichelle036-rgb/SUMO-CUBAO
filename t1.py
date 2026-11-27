import os, sys
sys.path.append(os.path.join(os.environ['SUMO_HOME'], 'tools'))
import sumolib

net = sumolib.net.readNet("map.net.xml")

e1 = net.getEdge("780157093#1")
e2 = net.getEdge("1289412180")

print("Edge 1 exists:", e1 is not None)
print("Edge 2 exists:", e2 is not None)

if e1 and e2:
    print("Edge 1 allows pedestrian:", e1.allows("pedestrian"))
    print("Edge 2 allows pedestrian:", e2.allows("pedestrian"))
    print("Connected?", e2 in e1.getOutgoing().keys() or e1 in e2.getOutgoing().keys())
    print("From", e1.getID(), "outgoing:", [e.getID() for e in e1.getOutgoing()])