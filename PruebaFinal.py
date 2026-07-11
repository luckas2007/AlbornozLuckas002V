def mostrar_menu():
    print("MenuPrincipal")
    print("1.Unidades por categoria")
    print("2.Busqueda de productos por rango de precio")
    print("3.Actualizar precio de producto")
    print("4.Agregar producto")
    print("5.Eliminar producto")
    print("6.Salir")
def leer_opcion():
    while True:
        try:
            opcion=int(input("ingrese una opcion"))
            if 1 <= opcion <=6:
                return opcion
            print("sleccione una opcion valida")
        except ValueError:
            print("seleccione opcion valida")

def unidades_categoria():
    total=0
    cat_lower=categoria.strip().lower()
    for codigo, datos in productos.items():
        if datos[1].strip.lower()==cat_lower:
            total+=stock[codigo][1]
    print(f"el total de unidades disponibles es {total}")

def busqueda_precio(productos, stock, precio_min, precio_max):
    encontrados=[]
    for codigo, datos_stock in stock.items():
        precio=datos_stock[0]
        unidades=datos_stock[1]    
    if precio_min <= precio <= precio_max and unidades > 0:
      nombre=productos[codigo][0]
      encontrados.append(f"{nombre} {codigo}")       
    if encontrados:    
        encontrados.sort()
        print(f"estos son los productos encontrados {encontrados}")
    else:
         print("no hay productos de ese rango")

def actualizar_precio(productos, stock, codigo, nuevo_precio):
  if buscar_codigo(stock, codigo):
    clave_real = obtener_clave_real(stock, codigo)
    stock[clave_real][0] = nuevo_precio
    return True
  return False

def validar_codigo_nuevo(diccionario, codigo):
  if not codigo.strip():
    return False
  return not buscar_codigo(diccionario, codigo)

def validar_texto(texto):
  return bool(texto.strip())
def validar_peso(peso):
  try:
    val = float(peso)
    return val > 0
  except ValueError:
    return False
def validar_si_no(opcion):
  return opcion.strip().lower() in ['si', 'no']
def validar_precio(precio):
  try:
    val = int(precio)
    return val > 0
  except ValueError:
    return False
def validar_unidades(unidades):
  try:
    val = int(unidades)
    return val >= 0
  except ValueError:
    return False
def agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
  if buscar_codigo(productos, codigo):
    return False   
  cod = codigo.strip().upper()
  importado = True if es_importado.strip().lower() == 'si' else False
  cachorro = True if es_para_cachorro.strip().lower() == 'si' else False  
  productos[cod] = [nombre.strip(), categoria.strip(), marca.strip(), float(peso_kg), importado, cachorro]  
  stock[cod] = [int(precio), int(unidades)]
  return True

def eliminar_producto(productos, stock, codigo):
  if buscar_codigo(productos, codigo):
    clave_real = obtener_clave_real(productos, codigo)
    del productos[clave_real]
    del stock[clave_real]
    return True
  return False

def main():

  productos_db = {
    'm001': ['alimento premium', 'comida', 'dogplus', 10.0, True, False],
    'm002': ['arena aglomerante', 'higiene', 'catclean', 8.0, False, False],
    'm003': ['snack dental', 'snack', 'bitejoy', 1.0, True, True],
    'm004': ['shampoo ', 'higiene', 'petcare', 0.5, False, True],
    'm005': ['correa', 'accesorio', 'walkPro', 0.3, True, False],
    'm006': ['cama mediana', 'accesorio', 'cozypet', 2.0, False, False]
  }
  stock_db = {
    'm001': [32990, 12],
    'm002': [9990, 0],
    'mM003': [5490, 25],
    'm004': [7990, 5],
    'm005': [11990, 7],
    'm006': [24990, 3]
  }

  menu_activo = True
  while menu_activo:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
      cat = input("ingrese categoria que desee consultar: ")
      unidades_categoria(productos_db, stock_db, cat)
    
    elif opcion == 2:
      while True:
        try:
          precio_min = int(input("igrese precio maximo: "))
          precio_max = int(input("ingrese precio maximo: "))
          if p_min >= 0 and p_min <= p_max:
            busqueda_precio(productos_db, stock_db, p_min, p_max)
            break
          else:
            print("el precio maximo debe ser mayor o igual a cero y menor o igual al maximo.")
        except ValueError:
          print("debe ingresar un valor entero")

    elif opcion == 3:
      continuar = 'si'
      while continuar.lower() == 's':
        cod=input("ingrese codigo del producto:")
        try:
          nuevo_p=int(input("ingresar nuevo precio:"))
          if nuevo_p > 0:
            exito = actualizar_precio(productos_db, stock_db, cod, nuevo_p)
            if exito:
              print("se actualizo el precio")
            else:
              print("el codigo no existe")
          else:
            print("el precio debe ser un numero positivo.")
        except ValueError:
          print("el precio debe ser un numero entero.")
        continuar = input("desea seguir actualizando precios?:").strip()

    elif opcion == 4:
      cod=input("ingrese codigo del producto: ")
      if not validar_codigo_nuevo(productos_db, cod):
        print("error:el codigo no puede estar vacio.")
        continue
      nom = input("ingrese el nombre: ")
      if not validar_texto(nom):
        print("error:el nombre no puede estar vacio.")
        continue
      cat = input("ingrese la categoria: ")
      if not validar_texto(cat):
        print("error:la categoria no puede estar vacia.")
        continue
      mar = input("ingrese la marca:")
      if not validar_texto(mar):
        print("error:la marca no puede estar vacia.")
        continue
      peso = input("ingrese peso kg: ")
      if not validar_peso(peso):
        print("error:debe ser un peso mayor a cero.")
        continue
      imp = input("es importado?: ")
      if not validar_si_no(imp):
        print("error:debe ingresar si o no.")
        continue
      cach = input("es para cachorro?: ")
      if not validar_si_no(cach):
        print("error: debe responder si o no.")
        continue
      prec = input("ingrese precio: ")
      if not validar_precio(prec):
        print("error: debe ser un precio entero mayor a cero.")
        continue
      uni = input("ingrese unidades: ")

      if not validar_unidades(uni):
        print("error: deben ser un numero entero mayor o igual a cero.")
        continue
      exito = agregar_producto(productos_db, stock_db, cod, nom, cat, mar, peso, imp, cach, prec, uni)
      if exito:
        print("el producto fue agregado")
      else:
        print("el codigo ya existe")
    elif opcion == 5:
      cod = input("ingrese el codigo del producto a eliminar: ")
      exito = eliminar_producto(productos_db, stock_db, cod)
      if exito:
        print("el producto fue eliminado")
      else:
        print("el codigo no existe")
    elif opcion==6:
      print("fin del programa.")
      menu_activo = False

if __name__ == "__main__":
    main()
