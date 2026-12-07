#---------------my_installs--------------------
import random
import csv
import numpy as np
import math
from qiskit import qasm3
from qrisp import QuantumFloat, QuantumDictionary, auto_uncompute, z, h
from qrisp.algorithms.grover import grovers_alg
#from qrisp_openquantum import OpenQuantumBackend
#from unq_extact import unique_list
#---------------terminal_installs---------------
import sympy
from qrisp.misc.utility import *
from qrisp.misc import *
#-----------------------------------------------
from unique_val import unique_list
#-----------------------------------------------
def Durr_hoyer1(data):
    # creating index qubits
   
    n = len(data)
    n_idx_qbits = math.ceil(math.log2(n))
    index_type = QuantumFloat(n_idx_qbits)

    # creating value -ancilla- qubits
    
    max_val = max(abs(x) for x in data)
    n_val_qubits = math.ceil(math.log2(max_val+1))
    is_signed = any(x < 0 for x in data)
    value_type = QuantumFloat(n_val_qubits,signed=is_signed)

    # creating QRAM to lookup the ancilla value qubits 
    
    q_dic = QuantumDictionary(return_type=value_type)
    for idx,val in enumerate(data):
        q_dic[idx] = val

    # create the "threshold" for BBHT
    
    best_idx = random.randint(0,n-1)
    best_val = data[best_idx]
    # defining the oracle
    @auto_uncompute  
    def phase_oracle (index_qf,threshold):
        val_qubits = q_dic[index_qf] # ancilla qubits hold the value of data set 
        
        is_smaller = (val_qubits<threshold) # ancilla qubit that hold the phase effect 
        z(is_smaller)

    m = 1
    lam = 6/5
    max_iterations = math.ceil(22.5 * math.sqrt(n)) 
    total_steps = 0
    # definng a list to calculate the number of qubits and gates later
    circuit_list=[]
    
    # while loop runs till we reach the max_iteraions limit
    while total_steps < max_iterations :
        index_qf=QuantumFloat(n_idx_qbits)
        steps = random.randint(0,math.floor(m)-1)
        total_steps+=steps
        # applying grover with BBHT iteraions
        if steps > 0:
            grovers_alg(index_qf,
                        oracle_function=phase_oracle,
                        kwargs={"threshold":best_val},
                        iterations=steps)
        else:
            h(index_qf)


        # measuring!
        '''oq = OpenQuantumBackend(
        backend="ionq:forte-1",
        shots=100,
        client_id=
        client_secret = b4802d39f2510f62218c162852f404a1c283368609f23a73e7ad0d6f7fde1aa5)
'''
        measurements = index_qf.get_measurement( shots=1)
        # compile the circuit 
        qc = index_qf.qs.compile()
        qiskit_qc = qc.to_qiskit()

        with open("converted_circuit.qasm", "w") as f:
            f.write(qasm3.dumps(qiskit_qc))
        circuit_list.append({
            "steps": steps,
            "qubits": qc.num_qubits(),
            "total_gates": sum(qc.count_ops().values()),
            "cnot_gates": qc.cnot_count(),
            "depth": qc.depth(),
            "gate_breakdown": qc.count_ops()
        })

        measured_idx = int(next(iter(measurements)))

        if measured_idx < n:
            candidate_value = data[measured_idx]
            if candidate_value < best_val:
                best_idx = measured_idx
                best_val = candidate_value
                m = 1
            else:
                m = min(m*lam,np.sqrt(n))
# import the result of gates and qubits into csv file (XXXXXXXXXXXXXXXXXXXXXXXXX)
    if circuit_list:
        max_qubits = max(row["qubits"] for row in circuit_list)
        max_total_gates = max(row["total_gates"] for row in circuit_list)
        print(f"Biggest number of qubits used: {max_qubits}")
        print(f"Biggest number of total_gates used: {max_total_gates}")
        filename = "circuit_metrics.csv"
        fieldnames = list(circuit_list[0].keys())
            
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(circuit_list)
                
        print(f"Saved {len(circuit_list)} circuit runs to {filename}")
        
    return best_idx,best_val
# wrape this piece of code so it doesn't work till the this file run
if __name__ == "__main__":
# the data 


    first_100 = unique_list[:100]
    scale = 100
    scaled_data  = [round(value * scale) for value in first_100]
        
    min_idx,min_val = Durr_hoyer1(scaled_data)
    print(f"\nFinal Result -> Minimum Value: {min_val/scale} at Index: {min_idx}")
    
    



    




	
	
	