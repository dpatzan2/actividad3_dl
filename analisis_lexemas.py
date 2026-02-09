"""
Construcción Directa de DFA para reconocimiento de lexemas
"""


def identificar_lexemas():
    """Identifica los tipos de lexemas en el código"""
    print("IDENTIFICACIÓN DE TIPOS DE LEXEMAS")
    
    tipos_token = [
        ("Constante numérica", r"[0-9]+(\.[0-9]+)?"),
        ("Identificador", r"[A-Za-z_][A-Za-z0-9_]*")
    ]
    
    return tipos_token


def mostrar_regex_aumentada():
    """Muestra la regex aumentada para construcción directa"""
    print("\nPATRÓN SELECCIONADO: CONSTANTE NUMÉRICA ENTERA")
    print("\nExpresión regular: [0-9]+")
    print("Ejemplos en el código: 3, 2, 5, 4, 100")
    
    print("\nREGEX AUMENTADA")
    print("\nRegex original: [0-9]+")
    print("Equivalente: D D* donde D = 0|1|2|3|4|5|6|7|8|9")
    print("\nRegex aumentada (con marcador final #):")
    print("  ( D . D* ) . #")
    print("\nNotación:")
    print("  D = 0|1|2|3|4|5|6|7|8|9  (dígito)")
    print("  . = concatenación")
    print("  * = clausura de Kleene")
    print("  # = marcador final")


def crear_mapeo_posiciones():
    """Crea el mapeo de posiciones a símbolos"""
    print("\nÁRBOL SINTÁCTICO CON POSICIONES")
    
    mapa_pos = {}
    contador = 1
    
    # Dígitos para la primera parte (D)
    for d in "0123456789":
        mapa_pos[contador] = d
        contador += 1
    
    # Dígitos para la parte de Kleene (D*)
    for d in "0123456789":
        mapa_pos[contador] = d
        contador += 1
    
    # Marcador final
    marcador_final = contador
    mapa_pos[marcador_final] = '#'
    
    print("\nAsignación:")
    print(f"  Posiciones 1-10:  dígitos 0-9")
    print(f"  Posiciones 11-20: dígitos 0-9 (Kleene)")
    print(f"  Posición {marcador_final}:      marcador #")
    
    return mapa_pos, marcador_final


def calcular_anulable(marcador_final):
    """Calcula la función anulable para cada nodo"""
    print("\nFUNCIÓN ANULABLE")
    print("\nAplicando las reglas de la función anulable(n):\n")
    
    anulable = {}
    
    print("  Hoja ε -> verdadero")
    print("  Hoja i -> falso")
    print("  c₁|c₂ -> anulable(c₁) or anulable(c₂)")
    print("  c₁c₂ -> anulable(c₁) and anulable(c₂)")
    print("  c₁* -> verdadero\n")
    
    # Hojas
    for pos in range(1, marcador_final + 1):
        anulable[f"L{pos}"] = False
    
    # n = c₁|c₂ (OR)
    print("  n = c₁|c₂ -> anulable(c₁) or anulable(c₂)")
    anulable["D1"] = False
    anulable["D2"] = False
    
    # n = c₁c₂ (concatenación)
    print("  n = c₁c₂ -> anulable(c₁) and anulable(c₂)")
    anulable["S1"] = True
    anulable["R"] = False and True
    anulable["Root"] = False and False
    
    # n = c₁* (Kleene star)
    print("  n = c₁* -> verdadero")
    anulable["S1"] = True
    
    print("\nTabla de anulable:")
    print(f"  L1-L20 (dígitos):  {anulable['L1']}")
    print(f"  L{marcador_final} (#):           {anulable[f'L{marcador_final}']}")
    print(f"  D1 (OR dígitos 1): {anulable['D1']}")
    print(f"  D2 (OR dígitos 2): {anulable['D2']}")
    print(f"  S1 (D2*):          {anulable['S1']}")
    print(f"  R (D1 . S1):       {anulable['R']}")
    print(f"  Root (R . #):      {anulable['Root']}")
    
    return anulable


def calcular_primera_posicion(marcador_final):
    """Calcula la función primera posición para cada nodo"""
    print("\nFUNCIÓN PRIMERA POSICIÓN")
    print("\nReglas:")
    print("  Hoja ε -> ()")
    print("  Hoja i -> {i}")
    print("  c₁|c₂ -> primeraPos(c₁) U primeraPos(c₂)")
    print("  c₁c₂ -> if anulable(c₁) then primeraPos(c₁) U primeraPos(c₂) else primeraPos(c₁)")
    print("  c₁* -> primeraPos(c₁)\n")
    
    primera_pos = {}
    
    # Hojas
    for pos in range(1, marcador_final + 1):
        primera_pos[f"L{pos}"] = {pos}
    
    # n = c₁|c₂
    print("  n = c₁|c₂ -> primeraPosicion(c₁) U primeraPosicion(c₂)")
    primera_pos["D1"] = set(range(1, 11))
    primera_pos["D2"] = set(range(11, 21))
    
    # n = c₁c₂
    print("  n = c₁c₂ -> if anulable(c₁) then primeraPosicion(c₁) U primeraPosicion(c₂)")
    print("              else primeraPosicion(c₁)")
    primera_pos["S1"] = primera_pos["D2"].copy()
    primera_pos["R"] = primera_pos["D1"].copy()
    primera_pos["Root"] = primera_pos["R"].copy()
    
    # n = c₁*
    print("  n = c₁* -> primeraPosicion(c₁)")
    primera_pos["S1"] = primera_pos["D2"].copy()
    
    print("\nTabla de primeraPosicion:")
    print(f"  L1-L10:  {sorted(primera_pos['L1'])}")
    print(f"  L11-L20: {sorted(primera_pos['L11'])}")
    print(f"  L{marcador_final}:     {sorted(primera_pos[f'L{marcador_final}'])}")
    print(f"  D1:      {sorted(primera_pos['D1'])}")
    print(f"  D2:      {sorted(primera_pos['D2'])}")
    print(f"  S1:      {sorted(primera_pos['S1'])}")
    print(f"  R:       {sorted(primera_pos['R'])}")
    print(f"  Root:    {sorted(primera_pos['Root'])}")
    
    return primera_pos


def calcular_ultima_posicion(marcador_final):
    """Calcula la función última posición para cada nodo"""
    print("\nFUNCIÓN ÚLTIMA POSICIÓN")
    print("\nReglas:")
    print("  Hoja ε -> ()")
    print("  Hoja i -> {i}")
    print("  c₁|c₂ -> ultimaPos(c₁) U ultimaPos(c₂)")
    print("  c₁c₂ -> if anulable(c₁) then ultimaPos(c₁) U ultimaPos(c₂) else ultimaPos(c₂)")
    print("  c₁* -> ultimaPos(c₁)\n")
    
    ultima_pos = {}
    
    # Hojas
    for pos in range(1, marcador_final + 1):
        ultima_pos[f"L{pos}"] = {pos}
    
    # n = c₁|c₂
    print("  n = c₁|c₂ -> ultimaPosicion(c₁) U ultimaPosicion(c₂)")
    ultima_pos["D1"] = set(range(1, 11))
    ultima_pos["D2"] = set(range(11, 21))
    
    # n = c₁c₂
    print("  n = c₁c₂ -> if anulable(c₁) then ultimaPosicion(c₁) U ultimaPosicion(c₂)")
    print("              else ultimaPosicion(c₂)")
    ultima_pos["S1"] = ultima_pos["D2"].copy()
    ultima_pos["R"] = ultima_pos["S1"].copy()
    ultima_pos["Root"] = ultima_pos[f"L{marcador_final}"].copy()
    
    # n = c₁*
    print("  n = c₁* -> ultimaPosicion(c₁)")
    ultima_pos["S1"] = ultima_pos["D2"].copy()
    
    print("\nTabla de ultimaPosicion:")
    print(f"  L1-L10:  {sorted(ultima_pos['L1'])}")
    print(f"  L11-L20: {sorted(ultima_pos['L11'])}")
    print(f"  L{marcador_final}:     {sorted(ultima_pos[f'L{marcador_final}'])}")
    print(f"  D1:      {sorted(ultima_pos['D1'])}")
    print(f"  D2:      {sorted(ultima_pos['D2'])}")
    print(f"  S1:      {sorted(ultima_pos['S1'])}")
    print(f"  R:       {sorted(ultima_pos['R'])}")
    print(f"  Root:    {sorted(ultima_pos['Root'])}")
    
    return ultima_pos


def calcular_siguiente_posicion(anulable, primera_pos, ultima_pos, marcador_final, mapa_pos):
    """Calcula la función siguiente posición"""
    print("\nFUNCIÓN SIGUIENTE POSICIÓN")
    print("\nReglas para siguientePosicion:")
    print("  1. Si n es concatenación (c₁c₂):")
    print("     para cada última posición de c₁, todas las primeras posiciones de c₂")
    print("     se encuentran en siguiente posición")
    print("  2. Si n es clausura de Kleene (c*):")
    print("     para cada última posición de c, todas las primeras posiciones de c")
    print("     se encuentran en siguiente posición")
    
    siguiente_pos = {i: set() for i in range(1, marcador_final + 1)}
    
    # Regla 1: Concatenación R = D1 . S1
    for pos in ultima_pos["D1"]:
        siguiente_pos[pos].update(primera_pos["S1"])
        if anulable["S1"]:
            siguiente_pos[pos].update(primera_pos[f"L{marcador_final}"])
    
    # Regla 1: Concatenación Root = R . marcador
    for pos in ultima_pos["R"]:
        siguiente_pos[pos].update(primera_pos[f"L{marcador_final}"])
    
    # Regla 2: Kleene star S1 = D2*
    for pos in ultima_pos["D2"]:
        siguiente_pos[pos].update(primera_pos["D2"])
        siguiente_pos[pos].update(primera_pos[f"L{marcador_final}"])
    
    print("\nTabla de siguientePosicion:")
    print(f"{'Pos':>4} | {'Símbolo':^7} | {'Siguiente_pos':^30}")
    print("-" * 52)
    for pos in sorted(siguiente_pos.keys()):
        simbolo = mapa_pos[pos]
        sig = ",".join(str(p) for p in sorted(siguiente_pos[pos])) if siguiente_pos[pos] else ""
        print(f"{pos:>4} | {simbolo:^7} | {sig:30}")
    
    return siguiente_pos


def construir_dfa(primera_pos, siguiente_pos, mapa_pos, marcador_final):
    """Construye el DFA usando las funciones calculadas"""
    print("\nCONSTRUCCIÓN DEL DFA")
    
    alfabeto = list("0123456789")
    estado_inicial = frozenset(primera_pos["Root"])
    estados = [estado_inicial]
    transiciones = {}
    cola = [estado_inicial]
    aceptantes = set()
    
    print(f"\nEstado inicial: S0 = {sorted(list(estado_inicial))}")
    
    while cola:
        estado_actual = cola.pop(0)
        
        if marcador_final in estado_actual:
            aceptantes.add(estado_actual)
        
        for simbolo in alfabeto:
            nuevo_estado = set()
            
            for pos in estado_actual:
                if mapa_pos[pos] == simbolo:
                    nuevo_estado.update(siguiente_pos[pos])
            
            nuevo_estado = frozenset(nuevo_estado)
            
            if nuevo_estado:
                transiciones[(estado_actual, simbolo)] = nuevo_estado
                
                if nuevo_estado not in estados:
                    estados.append(nuevo_estado)
                    cola.append(nuevo_estado)
    
    # Etiquetar estados
    etiquetas = {estado: f"S{i}" for i, estado in enumerate(estados)}
    
    print(f"\nEstados del DFA (total: {len(estados)}):")
    for i, estado in enumerate(estados):
        flags = []
        if estado == estado_inicial:
            flags.append("inicial")
        if estado in aceptantes:
            flags.append("aceptante")
        print(f"  {etiquetas[estado]}: {sorted(list(estado))} {' '.join(flags)}")
    
    print("\nTransiciones del DFA:")
    for estado in estados:
        trans_estado = {}
        for simbolo in alfabeto:
            dest = transiciones.get((estado, simbolo), None)
            if dest:
                trans_estado.setdefault(dest, []).append(simbolo)
        
        if trans_estado:
            for dest, simbolos in trans_estado.items():
                simbolos_str = ",".join(simbolos) if len(simbolos) < 5 else "0-9"
                print(f"  {etiquetas[estado]} --[{simbolos_str}]--> {etiquetas[dest]}")
    
    return estados, transiciones, estado_inicial, aceptantes, etiquetas, alfabeto


def minimizar_dfa(estados, transiciones, estado_inicial, aceptantes, etiquetas, alfabeto):
    """Minimiza el DFA usando el algoritmo de partición"""
    print("\nMINIMIZACIÓN DEL DFA")
    print("\nAlgoritmo de partición de estados:\n")
    
    # Partición inicial Pi0
    acept = set([s for s in estados if s in aceptantes])
    no_acept = set([s for s in estados if s not in aceptantes])
    
    Pi = []
    if acept:
        Pi.append(acept)
    if no_acept:
        Pi.append(no_acept)
    
    print("Pi0 (partición inicial):")
    for i, bloque in enumerate(Pi):
        etiquetas_bloque = [etiquetas[s] for s in bloque]
        print(f"  B{i} = {etiquetas_bloque}")
    
    iteracion = 0
    while True:
        iteracion += 1
        nueva_pi = []
        cambios = False
        
        print(f"\nRefinamiento Pi{iteracion}:")
        
        for bloque in Pi:
            firmas = {}
            for estado in bloque:
                firma = []
                for simbolo in alfabeto:
                    dest = transiciones.get((estado, simbolo), None)
                    bloque_dest = None
                    for j, b in enumerate(Pi):
                        if dest and dest in b:
                            bloque_dest = j
                            break
                    firma.append(bloque_dest)
                firma = tuple(firma)
                firmas.setdefault(firma, set()).add(estado)
            
            if len(firmas) == 1:
                nueva_pi.append(bloque)
                etiquetas_bloque = [etiquetas[s] for s in bloque]
                print(f"  Bloque sin cambio: {etiquetas_bloque}")
            else:
                cambios = True
                for k, sub_bloque in enumerate(firmas.values()):
                    etiquetas_sub = [etiquetas[s] for s in sub_bloque]
                    print(f"  Sub{k}: {etiquetas_sub}")
                    nueva_pi.append(sub_bloque)
        
        Pi = nueva_pi
        
        if not cambios:
            print("\nPartición estable alcanzada.")
            break
    
    print("\nPartición final:")
    for i, bloque in enumerate(Pi):
        etiquetas_bloque = [etiquetas[s] for s in bloque]
        print(f"  B{i} = {etiquetas_bloque}")
    
    # Construir DFA minimizado
    bloques = [frozenset(b) for b in Pi]
    map_estado_bloque = {}
    for bloque in bloques:
        for estado in bloque:
            map_estado_bloque[estado] = bloque
    
    trans_min = {}
    acep_min = set()
    inicio_min = map_estado_bloque[estado_inicial]
    
    for bloque in bloques:
        representante = next(iter(bloque))
        if representante in aceptantes:
            acep_min.add(bloque)
        
        for simbolo in alfabeto:
            dest = transiciones.get((representante, simbolo), None)
            if dest:
                bloque_dest = map_estado_bloque.get(dest)
                if bloque_dest:
                    trans_min[(bloque, simbolo)] = bloque_dest
    
    print("\nDFA minimizado:")
    for i, bloque in enumerate(bloques):
        flags = []
        if bloque == inicio_min:
            flags.append("inicial")
        if bloque in acep_min:
            flags.append("aceptante")
        etiquetas_bloque = [etiquetas[s] for s in bloque]
        print(f"  Q{i}: {etiquetas_bloque} {' '.join(flags)}")
    
    print("\nTransiciones del DFA minimizado:")
    for bloque in bloques:
        trans_bloque = {}
        for simbolo in alfabeto:
            dest = trans_min.get((bloque, simbolo), None)
            if dest:
                trans_bloque.setdefault(dest, []).append(simbolo)
        
        if trans_bloque:
            for dest, simbolos in trans_bloque.items():
                simbolos_str = ",".join(simbolos) if len(simbolos) < 5 else "0-9"
                idx_origen = bloques.index(bloque)
                idx_dest = bloques.index(dest)
                print(f"  Q{idx_origen} --[{simbolos_str}]--> Q{idx_dest}")
    
    return bloques, trans_min, inicio_min, acep_min, alfabeto


def simular_dfa(cadena, trans_table, estado_inic, estados_acept, etiq):
    """Simula el DFA con una cadena de entrada"""
    print(f"\nSimulación para la cadena: '{cadena}'")
    estado_actual = estado_inic
    print(f"  Estado inicial: {etiq[estado_actual]} = {sorted(list(estado_actual))}")
    
    paso = 0
    for simbolo in cadena:
        paso += 1
        estado_siguiente = trans_table.get((estado_actual, simbolo), None)
        if estado_siguiente:
            print(f"  Paso {paso}: leyendo '{simbolo}' -> {etiq[estado_siguiente]} = {sorted(list(estado_siguiente))}")
            estado_actual = estado_siguiente
        else:
            print(f"  Paso {paso}: leyendo '{simbolo}' -> NO HAY TRANSICIÓN")
            print(f"  Resultado: RECHAZADA (transición no definida)")
            return False
    
    if estado_actual in estados_acept:
        print(f"  Resultado: ACEPTADA (estado aceptante)")
        return True
    else:
        print(f"  Resultado: RECHAZADA (estado no aceptante)")
        return False


def demostrar_dfa(bloques, trans_min, inicio_min, acep_min, alfabeto):
    """Demuestra el funcionamiento del DFA con ejemplos"""
    print("\nDEMOSTRACIÓN DEL DFA")
    
    print("\nEjemplos del código Java:")
    print("  - '3' (línea 19: brewHealthPotion(3, 2))")
    print("  - '100' (línea 16: new PotionBrewer(..., 100.0))")
    print("  - '5' (línea 20: brewHealthPotion(5, 4))")
    
    # Preparar transiciones y etiquetas para simulación
    trans_min_estados = {}
    for bloque in bloques:
        for simbolo in alfabeto:
            dest = trans_min.get((bloque, simbolo), None)
            if dest:
                trans_min_estados[(bloque, simbolo)] = dest
    
    etiq_min = {bloque: f"Q{i}" for i, bloque in enumerate(bloques)}
    
    # Simular ejemplos
    simular_dfa("3", trans_min_estados, inicio_min, acep_min, etiq_min)
    simular_dfa("100", trans_min_estados, inicio_min, acep_min, etiq_min)
    simular_dfa("5", trans_min_estados, inicio_min, acep_min, etiq_min)
    simular_dfa("", trans_min_estados, inicio_min, acep_min, etiq_min)
    simular_dfa("abc", trans_min_estados, inicio_min, acep_min, etiq_min)



def main():
    """Función principal que ejecuta todo el análisis"""
    #Identificar lexemas
    identificar_lexemas()
    
    #Mostrar regex aumentada
    mostrar_regex_aumentada()
    
    #Crear mapeo de posiciones
    mapa_pos, marcador_final = crear_mapeo_posiciones()
    
    #Calcular anulable
    anulable = calcular_anulable(marcador_final)
    
    #Calcular primera posición
    primera_pos = calcular_primera_posicion(marcador_final)
    
    #Calcular última posición
    ultima_pos = calcular_ultima_posicion(marcador_final)
    
    #Calcular siguiente posición
    siguiente_pos = calcular_siguiente_posicion(anulable, primera_pos, ultima_pos, marcador_final, mapa_pos)
    
    #Construir DFA
    estados, transiciones, estado_inicial, aceptantes, etiquetas, alfabeto = construir_dfa(
        primera_pos, siguiente_pos, mapa_pos, marcador_final
    )
    
    #Minimizar DFA
    bloques, trans_min, inicio_min, acep_min, alfabeto = minimizar_dfa(
        estados, transiciones, estado_inicial, aceptantes, etiquetas, alfabeto
    )
    
    #Demostrar DFA
    demostrar_dfa(bloques, trans_min, inicio_min, acep_min, alfabeto)
    

    



if __name__ == "__main__":
    main()
