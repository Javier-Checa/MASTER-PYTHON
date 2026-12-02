## Ejercicio 56 ## 

def subsecuencia_palindromica_mas_larga(s):
    # Longitud de la cadena de caracteres s
    n = len(s)
    # Tabla para almacenar las longitudes de las subsecuencias palindrómicas
    dp = [[0] * n for _ in range(n)]
    # Tabla para almacenar las subsecuencias palindrómicas
    seq = [[""] * n for _ in range(n)]
    
    # Una sola letra siempre es un palíndromo
    for i in range(n):
        # Una sola letra es un palíndromo de longitud 1
        dp[i][i] = 1 
        # La subsecuencia palindrómica es la letra misma
        seq[i][i] = s[i]
    
    # Llenar la tabla dp
    for cl in range(2, n+1):  # cl es la longitud de la subcadena considerada
        for i in range(n - cl + 1):
            # j es el índice de fin de la subcadena
            j = i + cl - 1 
            # Si las dos letras en los índices i y j son las mismas y la longitud es 2
            if s[i] == s[j] and cl == 2: 
                # La longitud de la subsecuencia palindrómica es 2
                dp[i][j] = 2
                # La subsecuencia palindrómica está formada por las dos letras
                seq[i][j] = s[i] + s[j] 
            # Si las dos letras son las mismas
            elif s[i] == s[j]:
                # Añadir 2 a la longitud de la subsecuencia interna
                dp[i][j] = dp[i+1][j-1] + 2 
                # Añadir las dos letras en los extremos de la subsecuencia interna
                seq[i][j] = s[i] + seq[i+1][j-1] + s[j] 
            else:
                # Si al ignorar la letra de la derecha obtenemos una subsecuencia más larga
                if dp[i][j-1] > dp[i+1][j]: 
                    # Tomar la longitud máxima de la subsecuencia palindrómica
                    dp[i][j] = dp[i][j-1] 
                    # Tomar la subsecuencia correspondiente
                    seq[i][j] = seq[i][j-1] 
                else:
                    # De lo contrario, tomar la longitud ignorando la letra de la izquierda
                    dp[i][j] = dp[i+1][j] 
                    # Tomar la subsecuencia correspondiente
                    seq[i][j] = seq[i+1][j]
    
    # La longitud de la subsecuencia palindrómica más larga
    longitud_lsp = dp[0][n-1] 
    # La subsecuencia palindrómica más larga
    lsp = seq[0][n-1]
    
    return longitud_lsp, lsp  # Devolver la longitud y la subsecuencia

# Pruebas de verificación
s1 = "BBABCBCABAD"
longitud1, lsp1 = subsecuencia_palindromica_mas_larga(s1)
print(f"La longitud de la subsecuencia palindrómica más larga de '{s1}' es: {longitud1}")
print(f"La subsecuencia palindrómica más larga de '{s1}': {lsp1}")
print()
s2 = "AABCDEBAZ"
longitud2, lsp2 = subsecuencia_palindromica_mas_larga(s2)
print(f"La longitud de la subsecuencia palindrómica más larga de '{s2}' es: {longitud2}")
print(f"La subsecuencia palindrómica más larga de '{s2}': {lsp2}")
print()
s3 = "ABBDCACB"
longitud3, lsp3 = subsecuencia_palindromica_mas_larga(s3)
print(f"La longitud de la subsecuencia palindrómica más larga de '{s3}' es: {longitud3}")
print(f"La subsecuencia palindrómica más larga de '{s3}': {lsp3}")