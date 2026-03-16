import re

# ==========================================
# 1. Definición de los Nodos del AST
# ==========================================
class NodoAST:
    pass

class Numero(NodoAST):
    def __init__(self, valor):
        self.valor = valor
    def __repr__(self):
        return f"Num({self.valor})"

class OperacionBinaria(NodoAST):
    def __init__(self, izquierda, operador, derecha):
        self.izquierda = izquierda
        self.operador = operador
        self.derecha = derecha
    def __repr__(self):
        return f"OpBin({self.izquierda}, '{self.operador}', {self.derecha})"

# ==========================================
# 2. El Analizador Sintáctico (Parser)
# ==========================================
class SimpleParser:
    def __init__(self, texto):
        # Lexer ultra básico: extrae números y operadores descartando espacios
        self.tokens = re.findall(r'\d+|[+*]', texto)
        self.posicion = 0

    def token_actual(self):
        if self.posicion < len(self.tokens):
            return self.tokens[self.posicion]
        return None

    def avanzar(self):
        self.posicion += 1

    # Regla: factor -> NUMERO
    def parse_factor(self):
        token = self.token_actual()
        if token and token.isdigit():
            self.avanzar()
            return Numero(int(token))
        raise SyntaxError("Se esperaba un número")

    # Regla: termino -> factor ('*' factor)*
    def parse_termino(self):
        nodo_izquierdo = self.parse_factor()
        
        while self.token_actual() == '*':
            operador = self.token_actual()
            self.avanzar()
            nodo_derecho = self.parse_factor()
            # El nodo actual se convierte en el hijo izquierdo de la nueva operación
            nodo_izquierdo = OperacionBinaria(nodo_izquierdo, operador, nodo_derecho)
            
        return nodo_izquierdo

    # Regla: expresion -> termino ('+' termino)*
    def parse_expresion(self):
        nodo_izquierdo = self.parse_termino()
        
        while self.token_actual() == '+':
            operador = self.token_actual()
            self.avanzar()
            nodo_derecho = self.parse_termino()
            # Anidamiento para formar el árbol
            nodo_izquierdo = OperacionBinaria(nodo_izquierdo, operador, nodo_derecho)
            
        return nodo_izquierdo

# ==========================================
# 3. Ejecución y Prueba
# ==========================================
codigo_fuente = "3 + 4 * 5"
parser = SimpleParser(codigo_fuente)
ast_resultante = parser.parse_expresion()

print(f"Código fuente: {codigo_fuente}")
print(f"Estructura del AST: {ast_resultante}")