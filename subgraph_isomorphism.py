import subprocess
from argparse import ArgumentParser


class InputHandler:
    def __init__(self):
        self.num_of_G_nodes = 0
        self.G_edges = set() # not allowing duplicate edges
        self.num_of_H_nodes = 0
        self.H_edges = set() # not allowing duplicate edges

    def load_instance(self, input_file_name):
        with open(input_file_name, 'r') as file:
            # Take the input of:
            # number of nodes of graph G
            self.num_of_G_nodes = int(next(file).strip())
            # number of edges of graph G
            edge_count_g = int(next(file).strip())
            # ecact edges of graph G from the input
            self.G_edges = {tuple(sorted(map(int, next(file).strip().split()))) for _ in range(edge_count_g)}

            # number of nodes of graph H
            self.num_of_H_nodes = int(next(file).strip())
            # number of edges of graph H
            edge_count_h = int(next(file).strip())
            # ecact edges of graph H from the input
            self.H_edges = {tuple(sorted(map(int, next(file).strip().split()))) for _ in range(edge_count_h)}


    def validate_input(self):
        #print(f"num_of_G_nodes: {self.num_of_G_nodes}, num_of_H_nodes: {self.num_of_H_nodes}")
        #print(f"num_of_G_edges: {len(self.G_edges)}, num_of_H_edges: {len(self.H_edges)}")

        # if number nodes of graph G is less than num. of nodes of graph H
        if(self.num_of_G_nodes < self.num_of_H_nodes):
            print(f"Invalid input: num_of_G_nodes ({self.num_of_G_nodes}) >= num_of_H_nodes ({self.num_of_H_nodes}).")
            exit(1)
            
        # Check condition: m <= n*(n-1)/2
        if len(self.G_edges) > (self.num_of_G_nodes * (self.num_of_G_nodes - 1)) // 2:
            print("There are too many edges for graph G.")
            exit(1)
        if len(self.H_edges) > (self.num_of_H_nodes * (self.num_of_H_nodes - 1)) // 2:
            print("There are too many edges for graph H.")
            exit(1)

            
        for edge in self.G_edges:
            u, v = edge
            if u >= self.num_of_G_nodes or v >= self.num_of_G_nodes:
                print(f"Not valid edge in graph H: ({u}, {v})")
                exit(1)
            if u == v:
                print(f"Detected loop in graph G at the edge: {edge}.")
                exit(1)

        for edge in self.H_edges:
            u, v = edge
            if u >= self.num_of_H_nodes or v >= self.num_of_H_nodes:
                print(f"Not valid edge in graph H: ({u}, {v})")
                exit(1)
            if u == v:
                print(f"Detected loop in graph H at the edge: {edge}.")
                exit(1)


class Encoder:
    def __init__(self, g_nodes, g_edges, h_nodes, h_edges):
        self.g_nodes = g_nodes
        self.g_edges = g_edges
        self.h_nodes = h_nodes
        self.h_edges = h_edges
        self.variable_map_dict = {}
        self.variable_count = 0
    

    def encode(self):
        cnf = []
        max_variable = 0  # Na sledovanie najväčšieho čísla premennej
        
        
        def variable_map(u, v):
            mapped_value = u * self.g_nodes + v + 1
            self.variable_map_dict[mapped_value] = (u,v)
            return mapped_value # Funkcia na generovanie premenných x_{u,v}
        

        #1 Every vertex of graph H must be mapped to exact one vertex from graph G
        
        #1a) Every vertex from graph H must be mapped to at least one vertex from graph G
        for u in range(self.h_nodes):
            clause = [variable_map(u, v) for v in range(self.g_nodes)]
            cnf.append(clause)
            max_variable = max(max_variable, *clause)

            
        #1b) A vertex from graph H must be mapped to only one node G
            for v1 in range(self.g_nodes):
                for v2 in range(v1 + 1, self.g_nodes):
                    cnf.append([-variable_map(u, v1), -variable_map(u, v2)])
                    max_variable = max(max_variable, abs(variable_map(u, v1)), abs(variable_map(u, v2)))

        #2 No two H vertices can be mapped to the same vertex from graph G
        for v in range(self.g_nodes):
            for u1 in range(self.h_nodes):
                for u2 in range(u1 + 1, self.h_nodes):
                    cnf.append([-variable_map(u1, v), -variable_map(u2, v)])
                    max_variable = max(max_variable, abs(variable_map(u1, v)), abs(variable_map(u2, v)))

        #Choose only those edges from graph G ,which edges from graph H can be mapped to
        for (u1, u2) in self.h_edges:
            for v1 in range(self.g_nodes):
                for v2 in range(self.g_nodes):
                    if (v1, v2) not in self.g_edges:
                        cnf.append([-variable_map(u1, v1), -variable_map(u2, v2)])
                        max_variable = max(max_variable, abs(variable_map(u1, v1)), abs(variable_map(u2, v2)))

        variable_count = max_variable # Variable count is defined by the value of maximum value among variables

        return cnf, variable_count, len(cnf)


class SATSolver:
    def __init__(self, solver_name,output_name,verbosity):
        self.solver_name = solver_name
        self.output_name = output_name
        self.verbosity = verbosity
        

   
    
    
    
    def call_solver(self, cnf, variables_count):
    # print CNF into formula.cnf in DIMACS format
        with open(self.output_name, "w") as file:
            # Write the header
            file.write(f"p cnf {variables_count} {len(cnf)}\n")  # Ensure a newline after the header
            # Write each clause followed by a newline
            for clause in cnf:
                file.write(' '.join(str(lit) for lit in clause) + ' 0\n')  # Add ' 0' and newline at the end of each clause

        # call the solver and return the output
        return subprocess.run(['./' + self.solver_name, '-model', '-verb=' + str(self.verbosity), self.output_name], stdout=subprocess.PIPE)



    def print_result(self,result,variable_map_dict):
        for line in result.stdout.decode('utf-8').split('\n'):
            print(line)                 # print the whole output of the SAT solver to stdout, so you can see the raw output for yourself

        # check the returned result
        if (result.returncode == 20): # If unsattisfiable, send message
            print("Úloha je nesplnitelná")  
            print("Nepodarilo sa nájsť podgraf grafu G, ktorý by bol izomorfný grafu H")
            return

        # parse the model from the output of the solver
        # the model starts with 'v'
        model = []
        for line in result.stdout.decode('utf-8').split('\n'):
            if line.startswith("v"):    # there might be more lines of the model, each starting with 'v'
                vars = line.split(" ")
                vars.remove("v")
                model.extend(int(v) for v in vars)      

        print()
        print("##################################################################")
        print("##################[ Human readable result ]#######################")
        print("##################################################################")
        print()

        mapping = {}
        for var in model:
                if var > 0:
                    pair = variable_map_dict.get(var)
                    if pair is not None:  # Ensure that pair is not None before unpacking
                        u, v = pair
                        mapping[u] = v
        #print("Spracovaný model SAT solvera:", model)
        for h, g in mapping.items():
            print(f"Vertex {h} from the graph H is mapped to the vertex {g} of the graph G \n")
        



if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-i", "--input", required=True,default="Instances/input-solvable.in",type=str, help="Vstupný súbor instance.")
    parser.add_argument("-o", "--output", default="formula.cnf",type=str, help="Výstupný CNF súbor.")
    parser.add_argument("-s", "--solver", default="glucose-syrup",type=str, help="SAT solver.")
    parser.add_argument("-v","--verb",default=0,type=int,choices=range(0,2),help="Úroveň podrobnosti informácií Sat solvera.")

    args = parser.parse_args()

    handler = InputHandler()
    handler.load_instance(args.input)
    handler.validate_input()

    encoder = Encoder(handler.num_of_G_nodes, handler.G_edges, handler.num_of_H_nodes, handler.H_edges)
    cnf, variables_count, clauses_count = encoder.encode()

    solver = SATSolver(args.solver,args.output,args.verb)
    result = solver.call_solver(cnf, variables_count)
    solver.print_result(result, encoder.variable_map_dict)


       
