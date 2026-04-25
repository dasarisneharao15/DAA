# DFA Simulation Program
#Write a Python program to simulate a Deterministic Finite Automaton (DFA). The program should accept a transition table, initial state, final states, and an input string, then output whether the string is accepted or rejected. Define transition table
# Format: {state: {input_symbol: next_state}}
transition_table = {
    'q0': {'0': 'q0', '1': 'q1'},
    'q1': {'0': 'q2', '1': 'q1'},
    'q2': {'0': 'q0', '1': 'q1'}
}

# Initial state
initial_state = 'q0'

# Final (accepting) states
final_states = ['q2']

# Input string
input_string = input("Enter the input string: ")

# Start from initial state
current_state = initial_state

# Process each symbol in input string
for symbol in input_string:
    if symbol in transition_table[current_state]:
        current_state = transition_table[current_state][symbol]
    else:
        print("Invalid input symbol!")
        exit()

# Check if final state is reached
if current_state in final_states:
    print("String Accepted")
else:
    print("String Rejected")