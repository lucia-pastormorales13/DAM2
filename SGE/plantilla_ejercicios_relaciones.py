# -*- coding: utf-8 -*-

from odoo import models, fields


# ======================================================================
# EJERCICIO 1. ALUMNO Y CICLO
#
# Cada alumno estudia un ciclo y en un ciclo hay muchos alumnos.
# ======================================================================

class ciclo(models.Model):
    _name = 'instituto.ciclo'
    _description = 'Ciclo'

    name = fields.Char(string="Nombre", required=True)
    siglas = fields.Char(string="Siglas")
    horas = fields.Integer(string="Horas")
    alumno_id = fields.Many2one('instituo.alumno', 'ciclo_id', string= "Alumnos")
    


class alumno(models.Model):
    _name = 'instituto.alumno'
    _description = 'Alumno'

    name = fields.Char(string="Nombre", required=True)
    dni = fields.Char(string="DNI")
    fecha_nacimiento = fields.Date(string="Fecha de nacimiento")
    ciclo_id = fields.One2many('instituto.ciclo', string= "Ciclo")
    



# ======================================================================
# EJERCICIO 2. CIUDAD Y PROVINCIA
#
# Una ciudad pertenece a una provincia y una provincia tiene muchas ciudades.
# ======================================================================

class provincia(models.Model):
    _name = 'geo.provincia'
    _description = 'Provincia'
    
    name = fields.Char(string="Nombre", required=True)
    comunidad = fields.Char(string="Comunidad autónoma")
   
    ciudad_id = fields.One2Many('geo.ciudad', string= "Ciudades")

class ciudad(models.Model):
    _name = 'geo.ciudad'
    _description = 'Ciudad'
    
    name = fields.Char(string="Nombre", required=True)
    codigo_postal = fields.Char(string="Código postal")
    habitantes = fields.Integer(string="Habitantes")
    
    provincia_id = fields.Many2one('geo.provincia', 'ciudad_id', string = "Provincia")
    
    



# ======================================================================
# EJERCICIO 3. MASCOTA Y DUEÑO
#
# Una mascota tiene un dueño y un dueño puede tener varias mascotas.
# Si se borra el dueño, se borran sus mascotas.
# ======================================================================
#El field va en la tabla que depende d ela otra
class dueno(models.Model):
    _name = 'veterinaria.dueno'
    _description = 'Dueño'

    name = fields.Char(string="Nombre", required=True)
    telefono = fields.Char(string="Teléfono")
    mascota_id = fields.One2many('veterinaria.mascota', 'dueno_id', string = "Mascota")
    
    
    


class mascota(models.Model):
    _name = 'veterinaria.mascota'
    _description = 'Mascota'

    name = fields.Char(string="Nombre", required=True)
    especie = fields.Char(string="Especie")
    fecha_nacimiento = fields.Date(string="Fecha de nacimiento")
    dueno_id = fields.Many2one('veterinaria.dueno', 'mascota_id', Ondelete = 'Cascade', string = "Dueño")
    



# ======================================================================
# EJERCICIO 4. EMPLEADO Y DEPARTAMENTO
#
# Un empleado trabaja en un departamento.
# No se puede borrar un departamento que tenga empleados.
# ======================================================================

class departamento(models.Model):
    _name = 'rrhh.departamento'
    _description = 'Departamento'

    name = fields.Char(string="Nombre", required=True)
    planta = fields.Integer(string="Planta")
    
    id_empleado = fields.One2many( 'rrhh.epmleado', string ="Empleado")
    
    


class empleado(models.Model):
    _name = 'rrhh.empleado'
    _description = 'Empleado'

    name = fields.Char(string="Nombre", required=True)
    dni = fields.Char(string="DNI")
    salario = fields.Float(string="Salario")
    
    id_departamento = fields.Many2one('rrhh.departamento', 'empleado_id', Ondelete = 'Restrict', string = "Departamento")
    



# ======================================================================
# EJERCICIO 5. RECETA E INGREDIENTE
#
# Una receta lleva varios ingredientes y un ingrediente se usa en muchas recetas.
# ======================================================================

class ingrediente(models.Model):
    _name = 'cocina.ingrediente'
    _description = 'Ingrediente'

    name = fields.Char(string="Nombre", required=True)
    calorias = fields.Integer(string="Calorías")
    
    id_receta = fields.Many2many('cocina.receta',string =  "Recetas")
    


class receta(models.Model):
    _name = 'cocina.receta'
    _description = 'Receta'

    name = fields.Char(string="Nombre", required=True)
    tiempo = fields.Integer(string="Tiempo (minutos)")
    dificultad = fields.Selection([('facil', 'Fácil'),
                                   ('media', 'Media'),
                                   ('dificil', 'Difícil')],
                                  string="Dificultad")
    



# ======================================================================
# EJERCICIO 6. CANCIÓN Y ÁLBUM
#
# Una canción pertenece a un álbum.
# Desde el álbum se quiere ver la lista de sus canciones.
# ======================================================================

class album(models.Model):
    _name = 'musica.album'
    _description = 'Álbum'

    name = fields.Char(string="Título", required=True)
    anio = fields.Integer(string="Año")
    artista = fields.Char(string="Artista")
    
    id_cancion = fields.One2many('musica.cancion', 'id_album', string = "Canción")
    


class cancion(models.Model):
    _name = 'musica.cancion'
    _description = 'Canción'

    name = fields.Char(string="Título", required=True)
    duracion = fields.Float(string="Duración (minutos)")
    
    id_album = fields.Many2one('musica.album', 'id_cancion', string = "Album")
    



# ======================================================================
# EJERCICIO 7. CURSO ONLINE Y ALUMNO
#
# Un alumno se apunta a varios cursos y un curso tiene muchos alumnos.
# ======================================================================

class curso(models.Model):
    _name = 'online.curso'
    _description = 'Curso'

    name = fields.Char(string="Título", required=True)
    horas = fields.Integer(string="Horas")
    precio = fields.Float(string="Precio")
    


class alumno(models.Model):
    _name = 'online.alumno'
    _description = 'Alumno'

    name = fields.Char(string="Nombre", required=True)
    email = fields.Char(string="Email")
    
    id_curso = fields.Many2many('online.curso', string = "Curso")
    



# ======================================================================
# EJERCICIO 8. AULA Y ORDENADOR
#
# Un ordenador está en un aula.
# Desde el aula se quieren ver y añadir sus ordenadores.
# ======================================================================

class aula(models.Model):
    _name = 'centro.aula'
    _description = 'Aula'

    name = fields.Char(string="Nombre", required=True)
    planta = fields.Integer(string="Planta")
    
    id_ordenador = fields.One2many('centro.ordenador', string = "Ordenadores")
    


class ordenador(models.Model):
    _name = 'centro.ordenador'
    _description = 'Ordenador'

    name = fields.Char(string="Código", required=True)
    marca = fields.Char(string="Marca")
    ram = fields.Integer(string="RAM (GB)")
    
    id_aula = fields.Many2one('cantro.aula', 'id_ordenador', string = "Aula")
    



# ======================================================================
# EJERCICIO 9. GIMNASIO
#
# Un socio tiene una tarifa. Un socio se apunta a varias clases y en cada
# clase hay muchos socios. Cada clase la imparte un monitor.
# ======================================================================

class tarifa(models.Model):
    _name = 'gimnasio.tarifa'
    _description = 'Tarifa'

    name = fields.Char(string="Nombre", required=True)
    precio_mensual = fields.Float(string="Precio mensual")
    


class monitor(models.Model):
    _name = 'gimnasio.monitor'
    _description = 'Monitor'

    name = fields.Char(string="Nombre", required=True)
    especialidad = fields.Char(string="Especialidad")
    


class clase(models.Model):
    _name = 'gimnasio.clase'
    _description = 'Clase'

    name = fields.Char(string="Nombre", required=True)
    dia_semana = fields.Char(string="Día de la semana")
    hora = fields.Float(string="Hora")
    


class socio(models.Model):
    _name = 'gimnasio.socio'
    _description = 'Socio'

    name = fields.Char(string="Nombre", required=True)
    dni = fields.Char(string="DNI")
    fecha_alta = fields.Date(string="Fecha de alta")
    



# ======================================================================
# EJERCICIO 10. RESTAURANTE
#
# Una mesa tiene muchas comandas y cada comanda es de una mesa.
# Una comanda la atiende un camarero. En una comanda se piden varios platos
# y un plato aparece en muchas comandas.
# ======================================================================

class mesa(models.Model):
    _name = 'restaurante.mesa'
    _description = 'Mesa'

    name = fields.Char(string="Número", required=True)
    capacidad = fields.Integer(string="Capacidad")
    


class camarero(models.Model):
    _name = 'restaurante.camarero'
    _description = 'Camarero'

    name = fields.Char(string="Nombre", required=True)
    


class plato(models.Model):
    _name = 'restaurante.plato'
    _description = 'Plato'

    name = fields.Char(string="Nombre", required=True)
    precio = fields.Float(string="Precio")
    tipo = fields.Selection([('entrante', 'Entrante'),
                             ('principal', 'Principal'),
                             ('postre', 'Postre')], string="Tipo")
    


class comanda(models.Model):
    _name = 'restaurante.comanda'
    _description = 'Comanda'

    fecha = fields.Datetime(string="Fecha")
    pagada = fields.Boolean(string="Pagada")
    



# ======================================================================
# EJERCICIO 11. INMOBILIARIA
#
# Un piso pertenece a un propietario y está en una ciudad. Varios clientes
# pueden estar interesados en un piso, y un cliente en varios pisos.
# Desde el propietario se quieren ver sus pisos.
# ======================================================================

class ciudad(models.Model):
    _name = 'inmobiliaria.ciudad'
    _description = 'Ciudad'

    name = fields.Char(string="Nombre", required=True)
    


class propietario(models.Model):
    _name = 'inmobiliaria.propietario'
    _description = 'Propietario'

    name = fields.Char(string="Nombre", required=True)
    telefono = fields.Char(string="Teléfono")
    


class cliente(models.Model):
    _name = 'inmobiliaria.cliente'
    _description = 'Cliente'

    name = fields.Char(string="Nombre", required=True)
    email = fields.Char(string="Email")
    


class piso(models.Model):
    _name = 'inmobiliaria.piso'
    _description = 'Piso'

    name = fields.Char(string="Dirección", required=True)
    metros = fields.Float(string="Metros")
    precio = fields.Float(string="Precio")
    



# ======================================================================
# EJERCICIO 12. TIENDA DE REPARACIONES
#
# Un equipo es de un cliente. Una reparación se hace sobre un equipo y la
# hace un técnico. En una reparación se cambian varios componentes.
# Si se borra el equipo, se borran sus reparaciones.
# ======================================================================

class cliente(models.Model):
    _name = 'reparaciones.cliente'
    _description = 'Cliente'

    name = fields.Char(string="Nombre", required=True)
    telefono = fields.Char(string="Teléfono")
    


class equipo(models.Model):
    _name = 'reparaciones.equipo'
    _description = 'Equipo'

    name = fields.Char(string="Modelo", required=True)
    tipo = fields.Selection([('portatil', 'Portátil'),
                             ('sobremesa', 'Sobremesa'),
                             ('movil', 'Móvil')], string="Tipo")
    marca = fields.Char(string="Marca")
    


class tecnico(models.Model):
    _name = 'reparaciones.tecnico'
    _description = 'Técnico'

    name = fields.Char(string="Nombre", required=True)
    


class componente(models.Model):
    _name = 'reparaciones.componente'
    _description = 'Componente'

    name = fields.Char(string="Nombre", required=True)
    precio = fields.Float(string="Precio")
    


class reparacion(models.Model):
    _name = 'reparaciones.reparacion'
    _description = 'Reparación'

    name = fields.Char(string="Descripción", required=True)
    fecha = fields.Date(string="Fecha")
    precio = fields.Float(string="Precio")
    



# ======================================================================
# EJERCICIO 13. VUELOS
#
# Un vuelo tiene un aeropuerto de origen y uno de destino. Un avión hace
# muchos vuelos. En un vuelo viajan muchos pasajeros y un pasajero hace
# muchos vuelos.
# ======================================================================

class aeropuerto(models.Model):
    _name = 'aerolinea.aeropuerto'
    _description = 'Aeropuerto'

    name = fields.Char(string="Nombre", required=True)
    ciudad = fields.Char(string="Ciudad")
    codigo_iata = fields.Char(string="Código IATA")
    


class avion(models.Model):
    _name = 'aerolinea.avion'
    _description = 'Avión'

    name = fields.Char(string="Modelo", required=True)
    plazas = fields.Integer(string="Plazas")
    


class pasajero(models.Model):
    _name = 'aerolinea.pasajero'
    _description = 'Pasajero'

    name = fields.Char(string="Nombre", required=True)
    dni = fields.Char(string="DNI")
    


class vuelo(models.Model):
    _name = 'aerolinea.vuelo'
    _description = 'Vuelo'

    name = fields.Char(string="Código", required=True)
    fecha = fields.Datetime(string="Fecha")
    



# ======================================================================
# EJERCICIO 14. EMPRESA
#
# Un empleado pertenece a un departamento. Cada empleado tiene un jefe,
# que también es un empleado. Desde un empleado se quiere ver la lista de
# las personas a su cargo.
# ======================================================================

class departamento(models.Model):
    _name = 'empresa.departamento'
    _description = 'Departamento'

    name = fields.Char(string="Nombre", required=True)
    


class empleado(models.Model):
    _name = 'empresa.empleado'
    _description = 'Empleado'

    name = fields.Char(string="Nombre", required=True)
    puesto = fields.Char(string="Puesto")
    salario = fields.Float(string="Salario")
    



# ======================================================================
# EJERCICIO 15. RED SOCIAL
#
# Un usuario publica muchas publicaciones y cada publicación es de un usuario.
# Un usuario da «me gusta» a muchas publicaciones. Un usuario sigue a muchos
# usuarios.
# ======================================================================

class usuario(models.Model):
    _name = 'social.usuario'
    _description = 'Usuario'

    name = fields.Char(string="Nombre de usuario", required=True)
    email = fields.Char(string="Email")
    


class publicacion(models.Model):
    _name = 'social.publicacion'
    _description = 'Publicación'

    texto = fields.Text(string="Texto")
    fecha = fields.Datetime(string="Fecha")
    
