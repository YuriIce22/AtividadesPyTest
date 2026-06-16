def classificar_idade(idade):
    if idade < 13:
        return 'Criança'
    elif idade < 20:
        return 'Adolecente'
    elif idade < 60:
        return 'Adulto'
    else: 
        return 'Idoso'