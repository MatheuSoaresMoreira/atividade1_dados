# atividade_1.py
from graphviz import Digraph
import random
import operator

# -----------------------------
# Classe do nó da árvore
# -----------------------------
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# -----------------------------
# Construção da árvore fixa: ( ( 7 + 3 ) * ( 5 - 2 ) )
# -----------------------------
def build_fixed_tree():
    left = Node('+', Node('7'), Node('3'))
    right = Node('-', Node('5'), Node('2'))
    root = Node('*', left, right)
    return root

# -----------------------------
# Função para visualizar a árvore com Graphviz
# -----------------------------
def visualize_tree(node, graph=None, count=[0]):
    if graph is None:
        graph = Digraph()
        graph.attr('node', shape='circle')

    node_id = str(count[0])
    graph.node(node_id, label=str(node.value))
    current_id = count[0]
    count[0] += 1

    if node.left:
        left_id = str(count[0])
        visualize_tree(node.left, graph, count)
        graph.edge(node_id, left_id)
    if node.right:
        right_id = str(count[0])
        visualize_tree(node.right, graph, count)
        graph.edge(node_id, right_id)

    return graph

# -----------------------------
# Geração de expressão aleatória simples
# -----------------------------
def generate_random_expression():
    operands = [str(random.randint(1, 9)) for _ in range(3)]
    operators = random.sample(['+', '-', '*', '/'], 2)

    # Exemplo de construção: (a op1 b) op2 c
    expr = f"( {operands[0]} {operators[0]} {operands[1]} ) {operators[1]} {operands[2]}"
    return expr

# -----------------------------
# Parser de expressão para árvore (suporte limitado)
# -----------------------------
def parse_expression(expr_tokens):
    def parse():
        token = next(tokens)
        if token == '(':
            left = parse()
            op = next(tokens)
            right = parse()
            next(tokens)  # descarta ')'
            return Node(op, left, right)
        else:
            return Node(token)

    tokens = iter(expr_tokens)
    return parse()

# -----------------------------
# Constrói árvore aleatória a partir de expressão
# -----------------------------
def build_random_tree():
    expr = generate_random_expression()
    print("Expressão aleatória gerada:", expr)
    tokens = expr.replace('(', ' ( ').replace(')', ' ) ').split()
    tree = parse_expression(tokens)
    return tree

# -----------------------------
# Função principal
# -----------------------------
def main():
    # Árvore fixa
    print("\nConstruindo árvore para expressão fixa: ( ( 7 + 3 ) * ( 5 - 2 ) )")
    fixed_tree = build_fixed_tree()
    fixed_graph = visualize_tree(fixed_tree)
    fixed_graph.render("arvore_fixa", format='png', cleanup=True)
    print("Árvore fixa salva como 'arvore_fixa.png'")

    # Árvore aleatória
    print("\nConstruindo árvore para expressão aleatória:")
    random_tree = build_random_tree()
    random_graph = visualize_tree(random_tree)
    random_graph.render("arvore_randomica", format='png', cleanup=True)
    print("Árvore randômica salva como 'arvore_randomica.png'")

if __name__ == "__main__":
    main()
