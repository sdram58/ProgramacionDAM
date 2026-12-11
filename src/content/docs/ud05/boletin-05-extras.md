---
title: "Boletín 5.3: Retos Avanzados y Proyectos Integradores de POO"
description: "8 grandes retos y proyectos completos de arquitectura orientada a objetos: Análisis de Riesgos, Inventario de Mascotas, Logística de Almacenes, Clínica Veterinaria SOFTVETClinic y Jerarquías Selladas Funcionales en Java 25 LTS."
draft: true
prev: false
next: false
sidebar:
  order: 5
  badge:
    text: "Retos Extras"
    variant: "danger"
---

Bienvenido al boletín de retos avanzados y proyectos integradores de la **Unidad 5: Programación orientada a objetos avanzada**.

> 💡 **Entrenamiento adicional:** En [CodeWars](https://www.codewars.com/) busca katas de nivel **6 kyu y 5 kyu** con las etiquetas `Object-oriented Programming`, `Design Patterns` y `Functional Programming`, y en [Acepta el Reto](https://www.aceptaelreto.com/) problemas de simulación y modelado de entidades. A continuación tienes **8 proyectos completos** con sus soluciones íntegras comentadas en Java 25 LTS.

---

### Reto 1: Sistema de Análisis de Riesgos (`Amenaza` Inmutable con *Wither-Setters* y Composición Segura)

#### Contexto y Planteamiento
En ciberseguridad (metodología MAGERIT), un sistema de análisis de riesgos modela **Activos** que sufren **Amenazas**, las cuales son mitigadas por **Salvaguardas**:
1. Diseña la clase **`Amenaza`** como una clase **100 % inmutable** (`final class`, atributos `private final String codigo`, `descripcion` y `double probabilidad`, `impacto` entre `0.0` y `10.0`).
   - **Requisito especial (*Inmutabilidad fluida*):** Mantén métodos `setProbabilidad(double)` y `setImpacto(double)` pero, en lugar de mutar el objeto actual, haz que **devuelvan una nueva instancia de `Amenaza`** con el cambio aplicado, dejando intacto el objeto original.
   - Sobrescribe `toString()`, `equals(Object)` y `hashCode()`.
2. Diseña la clase mutable **`Salvaguarda`** (`String nombre`, `double eficacia` entre `0.0` y `1.0`) e implementa en ella tanto un **constructor de copia** como el método **`clone()` (`Cloneable`)**.
3. Diseña la clase **`Activo`** (`String nombre`, `double valorEconomico`, `Amenaza amenazaPrincipal`, `Salvaguarda salvaguarda`):
   - Dado que `Amenaza` es inmutable, puede compartirse sin riesgo; pero dado que `Salvaguarda` es mutable, el constructor, el getter y el setter de `Activo` deben usar **copias defensivas** para garantizar una composición fuerte sin fugas de referencias.
   - Añade el método `calcularRiesgoResidual()` que calcule: `riesgoIntrinseco = valorEconomico * (probabilidad * impacto / 100.0)` reducido según la eficacia de la salvaguarda `riesgoIntrinseco * (1.0 - eficacia)`.

<details>
<summary>💡 Ver Solución Comentada</summary>

```java
import java.util.Objects;

public class Reto01AnalisisRiesgos {

    // 1. Clase Amenaza: Inmutable con métodos modificadores que retornan nuevas instancias
    public static final class Amenaza {
        private final String codigo;
        private final String descripcion;
        private final double probabilidad; // 0.0 a 10.0
        private final double impacto;      // 0.0 a 10.0

        public Amenaza(String codigo, String descripcion, double probabilidad, double impacto) {
            if (codigo == null || descripcion == null) {
                throw new IllegalArgumentException("Código y descripción son obligatorios.");
            }
            this.codigo = codigo;
            this.descripcion = descripcion;
            this.probabilidad = Math.max(0.0, Math.min(10.0, probabilidad));
            this.impacto = Math.max(0.0, Math.min(10.0, impacto));
        }

        public String getCodigo() { return this.codigo; }
        public String getDescripcion() { return this.descripcion; }
        public double getProbabilidad() { return this.probabilidad; }
        public double getImpacto() { return this.impacto; }

        // Setters funcionales (Wither pattern): no mutan this, devuelven un nuevo objeto
        public Amenaza setProbabilidad(double nuevaProbabilidad) {
            return new Amenaza(this.codigo, this.descripcion, nuevaProbabilidad, this.impacto);
        }

        public Amenaza setImpacto(double nuevoImpacto) {
            return new Amenaza(this.codigo, this.descripcion, this.probabilidad, nuevoImpacto);
        }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (o == null || getClass() != o.getClass()) return false;
            Amenaza amenaza = (Amenaza) o;
            return Double.compare(this.probabilidad, amenaza.probabilidad) == 0
                    && Double.compare(this.impacto, amenaza.impacto) == 0
                    && this.codigo.equals(amenaza.codigo)
                    && this.descripcion.equals(amenaza.descripcion);
        }

        @Override
        public int hashCode() {
            return Objects.hash(this.codigo, this.descripcion, this.probabilidad, this.impacto);
        }

        @Override
        public String toString() {
            return String.format("Amenaza[%s: '%s', prob=%.1f, imp=%.1f]",
                    this.codigo, this.descripcion, this.probabilidad, this.impacto);
        }
    }

    // 2. Clase Salvaguarda: Mutable pero provista de Constructor de Copia y clone()
    public static class Salvaguarda implements Cloneable {
        private String nombre;
        private double eficacia; // 0.0 (0%) a 1.0 (100%)

        public Salvaguarda(String nombre, double eficacia) {
            this.nombre = nombre;
            this.eficacia = Math.max(0.0, Math.min(1.0, eficacia));
        }

        // Constructor de copia
        public Salvaguarda(Salvaguarda original) {
            if (original == null) {
                throw new IllegalArgumentException("La salvaguarda a copiar no puede ser null.");
            }
            this.nombre = original.nombre;
            this.eficacia = original.eficacia;
        }

        public String getNombre() { return this.nombre; }
        public double getEficacia() { return this.eficacia; }
        public void setEficacia(double eficacia) { this.eficacia = Math.max(0.0, Math.min(1.0, eficacia)); }

        @Override
        public Salvaguarda clone() {
            try {
                return (Salvaguarda) super.clone();
            } catch (CloneNotSupportedException e) {
                throw new IllegalStateException("Error al clonar Salvaguarda", e);
            }
        }

        @Override
        public String toString() {
            return String.format("Salvaguarda['%s', eficacia=%.0f%%]", this.nombre, this.eficacia * 100);
        }
    }

    // 3. Clase Activo: Compuesta de Amenaza (inmutable) y Salvaguarda (mutable protegida)
    public static class Activo {
        private String nombre;
        private double valorEconomico;
        private Amenaza amenaza;
        private Salvaguarda salvaguarda;

        public Activo(String nombre, double valorEconomico, Amenaza amenaza, Salvaguarda salvaguarda) {
            this.nombre = nombre;
            this.valorEconomico = Math.max(0.0, valorEconomico);
            this.amenaza = amenaza; // Inmutable: seguro asignar directamente
            this.salvaguarda = (salvaguarda != null) ? new Salvaguarda(salvaguarda) : null;
        }

        public Amenaza getAmenaza() { return this.amenaza; }
        public void setAmenaza(Amenaza amenaza) { this.amenaza = amenaza; }

        public Salvaguarda getSalvaguarda() {
            return (this.salvaguarda != null) ? this.salvaguarda.clone() : null;
        }

        public void setSalvaguarda(Salvaguarda salvaguarda) {
            this.salvaguarda = (salvaguarda != null) ? new Salvaguarda(salvaguarda) : null;
        }

        public double calcularRiesgoResidual() {
            if (this.amenaza == null) return 0.0;
            double severidad = (this.amenaza.getProbabilidad() * this.amenaza.getImpacto()) / 100.0;
            double riesgoIntrinseco = this.valorEconomico * severidad;
            double factorMitigacion = (this.salvaguarda != null) ? (1.0 - this.salvaguarda.getEficacia()) : 1.0;
            return riesgoIntrinseco * factorMitigacion;
        }

        @Override
        public String toString() {
            return String.format("Activo['%s' (%.2f€) | %s | %s -> Riesgo Residual: %.2f€]",
                    this.nombre, this.valorEconomico, this.amenaza,
                    this.salvaguarda, calcularRiesgoResidual());
        }
    }

    public static void main(String[] args) {
        Amenaza rans = new Amenaza("A-01", "Ransomware Cifrado", 8.0, 9.0);
        Salvaguarda backup = new Salvaguarda("Backups Inmutables Offline", 0.85);

        Activo servidorBD = new Activo("Cluster PostgreSQL", 50_000.0, rans, backup);
        System.out.println("Estado inicial:\n  " + servidorBD);

        // Intentamos alterar la salvaguarda externa (comprobando la copia defensiva):
        backup.setEficacia(0.0);
        System.out.println("Tras intentar sabotear backup externo a 0%:\n  " + servidorBD);

        // Evolucionamos la amenaza inmutable generando un nuevo objeto con setProbabilidad:
        Amenaza ransAgravado = rans.setProbabilidad(10.0);
        servidorBD.setAmenaza(ransAgravado);
        System.out.println("Tras actualizar amenaza inmutable a probabilidad 10.0:\n  " + servidorBD);
    }
}
```
</details>

---

### Reto 2: Inventario de Tienda de Mascotas con Jerarquía Multinivel (`Mascota`, `Ave`, `Perro`, `Gato`, `Loro`, `Canario`)

#### Contexto y Planteamiento
Implementa la arquitectura completa para gestionar el inventario de una tienda de mascotas:
1. **Jerarquía de clases:**
   - Clase abstracta **`Mascota`**: atributos `protected String nombre`, `protected int edad`, `protected String estado` y `protected String fechaNacimiento`. Métodos abstractos `public abstract void muestra()`, `public abstract void habla()` y método concreto `public void cumplirAnios()`.
   - Subclases directas **`Perro`** (`raza`, `boolean pulgas`) y **`Gato`** (`color`, `boolean peloLargo`).
   - Subclase intermedia abstracta **`Ave extends Mascota`**: añade `protected String pico` y `protected boolean vuela`, y declara el método abstracto `public abstract void volar()`.
   - Subclases de `Ave`: **`Loro`** (`origen`) y **`Canario`** (`color`, `boolean canta`).
2. **Clase gestora `Inventario`:**
   - Almacena las mascotas en un array `private final Mascota[] animales` con un contador `numAnimales`.
   - Métodos para: listar resumen (`getClass().getSimpleName() + ": " + getNombre()`), mostrar todos los datos de un animal concreto por índice (`mostrarAnimal(int indice)`), mostrar las fichas completas de todos los animales, insertar mascota, eliminar mascota y vaciar el inventario.

<details>
<summary>💡 Ver Solución Comentada</summary>

```java
public class Reto02TiendaMascotas {

    public static abstract class Mascota {
        protected String nombre;
        protected int edad;
        protected String estado;
        protected String fechaNacimiento;

        public Mascota(String nombre, int edad, String estado, String fechaNacimiento) {
            this.nombre = nombre;
            this.edad = edad;
            this.estado = estado;
            this.fechaNacimiento = fechaNacimiento;
        }

        public String getNombre() { return this.nombre; }
        public void cumplirAnios() { this.edad++; }
        public void morir() { this.estado = "Fallecido"; }

        public abstract void muestra();
        public abstract void habla();
    }

    public static class Perro extends Mascota {
        private String raza;
        private boolean pulgas;

        public Perro(String nombre, int edad, String estado, String fechaNac, String raza, boolean pulgas) {
            super(nombre, edad, estado, fechaNac);
            this.raza = raza;
            this.pulgas = pulgas;
        }

        @Override
        public void muestra() {
            System.out.printf("🐕 Perro[nombre=%s, edad=%d, estado=%s, nac=%s, raza=%s, pulgas=%b]%n",
                    this.nombre, this.edad, this.estado, this.fechaNacimiento, this.raza, this.pulgas);
        }

        @Override
        public void habla() {
            System.out.println(this.nombre + " dice: ¡Guau, guau!");
        }
    }

    public static class Gato extends Mascota {
        private String color;
        private boolean peloLargo;

        public Gato(String nombre, int edad, String estado, String fechaNac, String color, boolean peloLargo) {
            super(nombre, edad, estado, fechaNac);
            this.color = color;
            this.peloLargo = peloLargo;
        }

        @Override
        public void muestra() {
            System.out.printf("🐈 Gato[nombre=%s, edad=%d, estado=%s, nac=%s, color=%s, peloLargo=%b]%n",
                    this.nombre, this.edad, this.estado, this.fechaNacimiento, this.color, this.peloLargo);
        }

        @Override
        public void habla() {
            System.out.println(this.nombre + " dice: ¡Miau, prrrr!");
        }
    }

    public static abstract class Ave extends Mascota {
        protected String pico;
        protected boolean vuela;

        public Ave(String nombre, int edad, String estado, String fechaNac, String pico, boolean vuela) {
            super(nombre, edad, estado, fechaNac);
            this.pico = pico;
            this.vuela = vuela;
        }

        public abstract void volar();
    }

    public static class Loro extends Ave {
        private String origen;

        public Loro(String nombre, int edad, String estado, String fechaNac,
                    String pico, boolean vuela, String origen) {
            super(nombre, edad, estado, fechaNac, pico, vuela);
            this.origen = origen;
        }

        @Override
        public void muestra() {
            System.out.printf("🦜 Loro[nombre=%s, edad=%d, pico=%s, vuela=%b, origen=%s]%n",
                    this.nombre, this.edad, this.pico, this.vuela, this.origen);
        }

        @Override public void habla() { System.out.println(this.nombre + " dice: ¡Hola pirata, dame pipas!"); }
        @Override public void volar() { System.out.println(this.nombre + " planea por la tienda."); }
    }

    public static class Canario extends Ave {
        private String color;
        private boolean canta;

        public Canario(String nombre, int edad, String estado, String fechaNac,
                       String pico, boolean vuela, String color, boolean canta) {
            super(nombre, edad, estado, fechaNac, pico, vuela);
            this.color = color;
            this.canta = canta;
        }

        @Override
        public void muestra() {
            System.out.printf("🐤 Canario[nombre=%s, edad=%d, pico=%s, color=%s, canta=%b]%n",
                    this.nombre, this.edad, this.pico, this.color, this.canta);
        }

        @Override public void habla() { System.out.println(this.nombre + " trina: ¡Pío, pío, tralara!"); }
        @Override public void volar() { System.out.println(this.nombre + " revolotea de percha en percha."); }
    }

    public static class Inventario {
        private final Mascota[] animales;
        private int numAnimales;

        public Inventario(int capacidadMaxima) {
            this.animales = new Mascota[Math.max(1, capacidadMaxima)];
            this.numAnimales = 0;
        }

        public boolean insertarAnimal(Mascota m) {
            if (m == null || this.numAnimales >= this.animales.length) {
                return false;
            }
            this.animales[this.numAnimales++] = m;
            return true;
        }

        public boolean eliminarAnimal(int indice) {
            if (indice < 0 || indice >= this.numAnimales) {
                return false;
            }
            for (int i = indice; i < this.numAnimales - 1; i++) {
                this.animales[i] = this.animales[i + 1];
            }
            this.animales[--this.numAnimales] = null;
            return true;
        }

        public void vaciarInventario() {
            for (int i = 0; i < this.numAnimales; i++) {
                this.animales[i] = null;
            }
            this.numAnimales = 0;
        }

        public void mostrarListaResumen() {
            System.out.println("=== RESUMEN DEL INVENTARIO ===");
            for (int i = 0; i < this.numAnimales; i++) {
                Mascota m = this.animales[i];
                System.out.printf(" [%d] %s -> %s%n", i, m.getClass().getSimpleName(), m.getNombre());
            }
        }

        public void mostrarAnimal(int indice) {
            if (indice < 0 || indice >= this.numAnimales) {
                System.out.println("Índice fuera de rango: " + indice);
                return;
            }
            this.animales[indice].muestra();
            this.animales[indice].habla();
        }

        public void mostrarTodosLosDatos() {
            System.out.println("=== FICHAS COMPLETAS DE MASCOTAS ===");
            for (int i = 0; i < this.numAnimales; i++) {
                this.animales[i].muestra();
                this.animales[i].habla();
            }
        }
    }

    public static void main(String[] args) {
        Inventario tienda = new Inventario(20);
        tienda.insertarAnimal(new Perro("Rex", 4, "Sano", "10/03/2022", "Pastor Alemán", false));
        tienda.insertarAnimal(new Gato("Mishi", 2, "Sano", "05/08/2024", "Blanco", true));
        tienda.insertarAnimal(new Loro("Paco", 12, "Sano", "01/01/2014", "Curvo", true, "Amazonas"));
        tienda.insertarAnimal(new Canario("Piolín", 1, "Sano", "15/04/2025", "Corto", true, "Amarillo", true));

        tienda.mostrarListaResumen();
        System.out.println("\nFicha individual [2]:");
        tienda.mostrarAnimal(2);
        System.out.println();
        tienda.mostrarTodosLosDatos();
    }
}
```
</details>

---

### Reto 3: Red Logística de Almacenes y Traslado de Productos con Control de Capacidad

#### Contexto y Planteamiento
Desarrolla una aplicación logística basada en dos clases con relación de **agregación** (`Producto` y `Almacen`), dado que los productos son entidades independientes que pueden trasladarse de un almacén a otro:
1. **`Producto`:** atributos `idProducto` (`int`), `nombre` (`String`), `precio` (`double`) y `cantidad` (`int` — unidades del lote).
2. **`Almacen`:** atributos `idAlmacen` (`int`), `nombre` (`String`), `capacidadMaxima` (`int` — número máximo de unidades sumando las cantidades de todos sus productos), un array `Producto[] productos` y un contador `numProductos`:
   - Método `public int getOcupacionActual()`: suma las cantidades de todos los productos alojados en el almacén.
   - Método `public boolean agregarProducto(Producto p)`: añade el producto únicamente si `getOcupacionActual() + p.getCantidad() <= capacidadMaxima`.
   - Método `public void subirPreciosPorcentaje(double porcentaje)`: incrementa el precio de todos los productos de ese almacén.
3. **Operaciones de Red Logística:**
   - Buscar un producto por su `nombre` en toda la red de almacenes (`Almacen[] red`) e indicar exactamente en qué almacén se encuentra.
   - Método `public static boolean moverProducto(int idProd, Almacen[] red, int idAlmacenDestino)`: localiza en qué almacén de la red se encuentra el producto `idProd`, verifica si el almacén destino tiene capacidad suficiente para acoger su `cantidad` y, en caso afirmativo, lo retira del almacén origen y lo ingresa en el almacén destino.

<details>
<summary>💡 Ver Solución Comentada</summary>

```java
public class Reto03LogisticaAlmacenes {

    public static class Producto {
        private final int idProducto;
        private String nombre;
        private double precio;
        private int cantidad;

        public Producto(int idProducto, String nombre, double precio, int cantidad) {
            this.idProducto = idProducto;
            this.nombre = nombre;
            this.precio = Math.max(0.0, precio);
            this.cantidad = Math.max(1, cantidad);
        }

        public int getIdProducto() { return this.idProducto; }
        public String getNombre() { return this.nombre; }
        public double getPrecio() { return this.precio; }
        public void setPrecio(double precio) { this.precio = Math.max(0.0, precio); }
        public int getCantidad() { return this.cantidad; }

        @Override
        public String toString() {
            return String.format("Prod[#%d '%s' | %.2f€ | %d uds]",
                    this.idProducto, this.nombre, this.precio, this.cantidad);
        }
    }

    public static class Almacen {
        private final int idAlmacen;
        private final String nombre;
        private final int capacidadMaxima;
        private final Producto[] productos;
        private int numProductos;

        public Almacen(int idAlmacen, String nombre, int capacidadMaxima, int maxLotes) {
            this.idAlmacen = idAlmacen;
            this.nombre = nombre;
            this.capacidadMaxima = capacidadMaxima;
            this.productos = new Producto[Math.max(1, maxLotes)];
            this.numProductos = 0;
        }

        public int getIdAlmacen() { return this.idAlmacen; }
        public String getNombre() { return this.nombre; }
        public int getNumProductos() { return this.numProductos; }
        public Producto getProducto(int indice) { return this.productos[indice]; }

        public int getOcupacionActual() {
            int suma = 0;
            for (int i = 0; i < this.numProductos; i++) {
                suma += this.productos[i].getCantidad();
            }
            return suma;
        }

        public boolean agregarProducto(Producto p) {
            if (p == null || this.numProductos >= this.productos.length) return false;
            if (getOcupacionActual() + p.getCantidad() > this.capacidadMaxima) {
                System.out.printf("❌ Capacidad insuficiente en '%s' (Ocupado: %d/%d, Lote: %d)%n",
                        this.nombre, getOcupacionActual(), this.capacidadMaxima, p.getCantidad());
                return false;
            }
            this.productos[this.numProductos++] = p;
            return true;
        }

        public boolean retirarProducto(int idProd) {
            for (int i = 0; i < this.numProductos; i++) {
                if (this.productos[i].getIdProducto() == idProd) {
                    for (int j = i; j < this.numProductos - 1; j++) {
                        this.productos[j] = this.productos[j + 1];
                    }
                    this.productos[--this.numProductos] = null;
                    return true;
                }
            }
            return false;
        }

        public void subirPreciosPorcentaje(double porcentaje) {
            for (int i = 0; i < this.numProductos; i++) {
                Producto p = this.productos[i];
                p.setPrecio(p.getPrecio() * (1.0 + porcentaje / 100.0));
            }
        }

        public void mostrarContenido() {
            System.out.printf("🏭 Almacén #%d '%s' [Ocupación: %d/%d uds]:%n",
                    this.idAlmacen, this.nombre, getOcupacionActual(), this.capacidadMaxima);
            if (this.numProductos == 0) {
                System.out.println("   (Vacío)");
            } else {
                for (int i = 0; i < this.numProductos; i++) {
                    System.out.println("   - " + this.productos[i]);
                }
            }
        }
    }

    public static void buscarProductoPorNombre(Almacen[] red, String nombreBuscado) {
        for (Almacen alm : red) {
            for (int i = 0; i < alm.getNumProductos(); i++) {
                Producto p = alm.getProducto(i);
                if (p.getNombre().equalsIgnoreCase(nombreBuscado)) {
                    System.out.printf("🔍 '%s' localizado en el almacén '%s' (%s)%n",
                            nombreBuscado, alm.getNombre(), p);
                    return;
                }
            }
        }
        System.out.println("🔍 El producto '" + nombreBuscado + "' no existe en ningún almacén.");
    }

    public static boolean moverProducto(int idProd, Almacen[] red, int idAlmacenDestino) {
        Almacen origen = null;
        Producto prodEncontrado = null;
        Almacen destino = null;

        for (Almacen alm : red) {
            if (alm.getIdAlmacen() == idAlmacenDestino) {
                destino = alm;
            }
            for (int i = 0; i < alm.getNumProductos(); i++) {
                Producto p = alm.getProducto(i);
                if (p.getIdProducto() == idProd) {
                    origen = alm;
                    prodEncontrado = p;
                }
            }
        }

        if (prodEncontrado == null || destino == null || origen == destino) {
            return false;
        }

        if (destino.agregarProducto(prodEncontrado)) {
            origen.retirarProducto(idProd);
            System.out.printf("✅ Traslado completado: '%s' movido de '%s' a '%s'.%n",
                    prodEncontrado.getNombre(), origen.getNombre(), destino.getNombre());
            return true;
        }
        return false;
    }

    public static void main(String[] args) {
        Almacen almNorte = new Almacen(1, "Logística Norte (Sagunto)", 100, 20);
        Almacen almSur   = new Almacen(2, "Logística Sur (Alicante)", 80, 20);
        Almacen[] red = { almNorte, almSur };

        almNorte.agregarProducto(new Producto(101, "Palet Placas Solares", 1200.0, 45));
        almNorte.agregarProducto(new Producto(102, "Inversor Híbrido", 650.0, 30));
        almSur.agregarProducto(new Producto(103, "Batería Litio", 900.0, 20));

        System.out.println("--- ESTADO ANTES DEL MOVIMIENTO ---");
        almNorte.mostrarContenido();
        almSur.mostrarContenido();

        System.out.println();
        buscarProductoPorNombre(red, "Inversor Híbrido");
        moverProducto(101, red, 2); // Mueve 45 uds a Sur (20 + 45 = 65 <= 80)
        moverProducto(102, red, 2); // Intenta mover 30 uds a Sur (65 + 30 = 95 > 80 -> Rechazado)

        System.out.println("\n--- ESTADO DESPUÉS DEL MOVIMIENTO ---");
        almNorte.mostrarContenido();
        almSur.mostrarContenido();
    }
}
```
</details>

---

### Reto 4: SOFTVETClinic — Sistema Integral de Gestión de Clínicas Veterinarias

#### Contexto y Planteamiento
Diseña el núcleo de dominio de **SOFTVETClinic**, un sistema de gestión de clínicas veterinarias con las siguientes reglas de negocio:
1. **Jerarquía de Personas:**
   - Clase abstracta `Persona(String dni, String nombre, String telefono)`.
   - Subclase `Cliente extends Persona`: posee un array `Animal[] mascotas` con contador `numMascotas`. **Regla crítica de integridad:** no se permite dar de baja a un cliente (por `dni`) si todavía tiene animales asociados.
   - Subclase abstracta `Empleado extends Persona` (`double salario`) → subclases `Veterinario` (`String numColegiado`, `String especialidad`) y `Auxiliar` (`String turno`).
2. **Animales, Actuaciones Clínicas y Facturación:**
   - `Animal(String chip, String nombre, String especie, Cliente propietario)` (sin duplicados por `chip`).
   - `Actuacion(int id, Animal animal, Veterinario veterinario, LocalDate fecha, double coste)` donde `enum EstadoActuacion { INICIADA, EN_PROCESO, FINALIZADA }` (nace en `INICIADA`). Incluye `finalizarActuacion()`.
   - `Factura(int numFactura, Actuacion actuacion)`: **solo puede generarse si la actuación figura en estado `FINALIZADA`** (en caso contrario lanza `IllegalStateException`).
   - Método en la clínica `calcularFacturacionMensual(int mes, int anio)`: suma el importe de todas las facturas emitidas en ese mes y año concretos.

<details>
<summary>💡 Ver Solución Comentada</summary>

```java
import java.time.LocalDate;

public class Reto04SoftVetClinic {

    public enum EstadoActuacion { INICIADA, EN_PROCESO, FINALIZADA }

    public static abstract class Persona {
        protected final String dni;
        protected String nombre;
        protected String telefono;

        public Persona(String dni, String nombre, String telefono) {
            this.dni = dni;
            this.nombre = nombre;
            this.telefono = telefono;
        }

        public String getDni() { return this.dni; }
        public String getNombre() { return this.nombre; }
        public String getTelefono() { return this.telefono; }
    }

    public static class Cliente extends Persona {
        private final Animal[] mascotas = new Animal[20];
        private int numMascotas = 0;

        public Cliente(String dni, String nombre, String telefono) {
            super(dni, nombre, telefono);
        }

        public boolean anadirMascota(Animal a) {
            if (a == null || this.numMascotas >= this.mascotas.length) return false;
            this.mascotas[this.numMascotas++] = a;
            return true;
        }

        public int getNumMascotas() { return this.numMascotas; }

        @Override
        public String toString() {
            return String.format("Cliente[%s - %s (%s) | Mascotas registradas: %d]",
                    this.dni, this.nombre, this.telefono, this.numMascotas);
        }
    }

    public static abstract class Empleado extends Persona {
        protected double salario;

        public Empleado(String dni, String nombre, String telefono, double salario) {
            super(dni, nombre, telefono);
            this.salario = Math.max(0.0, salario);
        }

        public double getSalario() { return this.salario; }
    }

    public static class Veterinario extends Empleado {
        private final String numColegiado;
        private final String especialidad;

        public Veterinario(String dni, String nombre, String telefono, double salario,
                           String numColegiado, String especialidad) {
            super(dni, nombre, telefono, salario);
            this.numColegiado = numColegiado;
            this.especialidad = especialidad;
        }

        @Override
        public String toString() {
            return String.format("Vet[%s (Col. %s, %s)]", this.nombre, this.numColegiado, this.especialidad);
        }
    }

    public static class Auxiliar extends Empleado {
        private final String turno;

        public Auxiliar(String dni, String nombre, String telefono, double salario, String turno) {
            super(dni, nombre, telefono, salario);
            this.turno = turno;
        }

        @Override
        public String toString() {
            return String.format("Auxiliar[%s (Turno %s)]", this.nombre, this.turno);
        }
    }

    public static class Animal {
        private final String chip;
        private final String nombre;
        private final String especie;
        private final Cliente propietario;

        public Animal(String chip, String nombre, String especie, Cliente propietario) {
            this.chip = chip;
            this.nombre = nombre;
            this.especie = especie;
            this.propietario = propietario;
        }

        public String getChip() { return this.chip; }
        public String getNombre() { return this.nombre; }
        public Cliente getPropietario() { return this.propietario; }

        @Override
        public String toString() {
            return String.format("Animal[%s | '%s' (%s) -> Dueño: %s]",
                    this.chip, this.nombre, this.especie, this.propietario.getNombre());
        }
    }

    public static class Actuacion {
        private final int id;
        private final Animal animal;
        private final Veterinario veterinario;
        private final LocalDate fecha;
        private final double coste;
        private EstadoActuacion estado;

        public Actuacion(int id, Animal animal, Veterinario vet, LocalDate fecha, double coste) {
            this.id = id;
            this.animal = animal;
            this.veterinario = vet;
            this.fecha = fecha;
            this.coste = Math.max(0.0, coste);
            this.estado = EstadoActuacion.INICIADA;
        }

        public int getId() { return this.id; }
        public LocalDate getFecha() { return this.fecha; }
        public double getCoste() { return this.coste; }
        public EstadoActuacion getEstado() { return this.estado; }

        public void finalizarActuacion() {
            this.estado = EstadoActuacion.FINALIZADA;
        }

        @Override
        public String toString() {
            return String.format("Actuación[#%d | %s | %s | Fecha: %s | %.2f€ | Estado: %s]",
                    this.id, this.animal.getNombre(), this.veterinario, this.fecha, this.coste, this.estado);
        }
    }

    public static class Factura {
        private final int numFactura;
        private final Actuacion actuacion;
        private boolean pagada;

        public Factura(int numFactura, Actuacion actuacion) {
            if (actuacion.getEstado() != EstadoActuacion.FINALIZADA) {
                throw new IllegalStateException(
                        "No se puede facturar la actuación #" + actuacion.getId() + " porque no está FINALIZADA.");
            }
            this.numFactura = numFactura;
            this.actuacion = actuacion;
            this.pagada = false;
        }

        public Actuacion getActuacion() { return this.actuacion; }
        public void pagarFactura() { this.pagada = true; }

        @Override
        public String toString() {
            return String.format("Factura[#%d | Actuación #%d (%s) | Importe: %.2f€ | Pagada: %b]",
                    this.numFactura, this.actuacion.getId(), this.actuacion.getFecha(),
                    this.actuacion.getCoste(), this.pagada);
        }
    }

    public static class ClinicaVeterinaria {
        private final Cliente[] clientes = new Cliente[100];
        private int numClientes = 0;
        private final Animal[] animales = new Animal[200];
        private int numAnimales = 0;
        private final Factura[] facturas = new Factura[500];
        private int numFacturas = 0;

        public boolean altaCliente(Cliente nuevo) {
            if (nuevo == null || this.numClientes >= this.clientes.length) return false;
            for (int i = 0; i < this.numClientes; i++) {
                if (this.clientes[i].getDni().equalsIgnoreCase(nuevo.getDni())) return false; // Evita duplicados por DNI
            }
            this.clientes[this.numClientes++] = nuevo;
            return true;
        }

        public boolean bajaClientePorDni(String dni) {
            for (int i = 0; i < this.numClientes; i++) {
                Cliente c = this.clientes[i];
                if (c.getDni().equalsIgnoreCase(dni)) {
                    if (c.getNumMascotas() > 0) {
                        System.out.println("❌ No se puede dar de baja a " + c.getNombre()
                                + " (" + dni + "): aún tiene " + c.getNumMascotas() + " mascota(s) asociada(s).");
                        return false;
                    }
                    for (int j = i; j < this.numClientes - 1; j++) {
                        this.clientes[j] = this.clientes[j + 1];
                    }
                    this.clientes[--this.numClientes] = null;
                    return true;
                }
            }
            return false;
        }

        public boolean altaAnimal(Animal a) {
            if (a == null || this.numAnimales >= this.animales.length) return false;
            for (int i = 0; i < this.numAnimales; i++) {
                if (this.animales[i].getChip().equalsIgnoreCase(a.getChip())) return false; // Evita duplicados por chip
            }
            a.getPropietario().anadirMascota(a);
            this.animales[this.numAnimales++] = a;
            return true;
        }

        public boolean registrarFactura(Factura f) {
            if (f == null || this.numFacturas >= this.facturas.length) return false;
            this.facturas[this.numFacturas++] = f;
            return true;
        }

        public double calcularFacturacionMensual(int mes, int anio) {
            double total = 0.0;
            for (int i = 0; i < this.numFacturas; i++) {
                LocalDate fecha = this.facturas[i].getActuacion().getFecha();
                if (fecha.getMonthValue() == mes && fecha.getYear() == anio) {
                    total += this.facturas[i].getActuacion().getCoste();
                }
            }
            return total;
        }
    }

    public static void main(String[] args) {
        ClinicaVeterinaria clinica = new ClinicaVeterinaria();
        Cliente cli = new Cliente("12345678A", "Marta Soler", "600112233");
        Veterinario vet = new Veterinario("87654321B", "Dr. Hugo Roca", "611223344", 2800.0, "COL-4699", "Cirugía");
        Auxiliar aux = new Auxiliar("99887766C", "Laura Gil", "622334455", 1650.0, "Mañana");
        System.out.println("Personal activo: " + vet + " | " + aux);

        clinica.altaCliente(cli);
        Animal kira = new Animal("CHIP-9001", "Kira", "Perro Labrador", cli);
        clinica.altaAnimal(kira);

        // Intento de baja de cliente con mascota asociada (debe ser bloqueado):
        clinica.bajaClientePorDni("12345678A");

        // Actuación clínica y facturación:
        Actuacion act1 = new Actuacion(1, kira, vet, LocalDate.of(2026, 3, 15), 85.50);
        act1.finalizarActuacion();
        Factura fac1 = new Factura(1001, act1);
        fac1.pagarFactura();
        clinica.registrarFactura(fac1);

        System.out.println(fac1);
        System.out.printf("Facturación de 03/2026: %.2f €%n", clinica.calcularFacturacionMensual(3, 2026));
    }
}
```
</details>

---

### Reto 5: Arquitectura de Aeronaves, Vuelos y Motor de Escenarios 2D

#### Contexto y Planteamiento
Resuelve dos problemas clásicos de decisión arquitectónica entre herencia e interfaces:
1. **Dominio Aeronáutico:**
   - Todas las aeronaves pueden `despegar(InstalacionAerea origen)` y `aterrizar(InstalacionAerea destino)` (clase abstracta `Aeronave` con `puedeOperarEn(InstalacionAerea)`).
   - Existen aeronaves civiles (`AvionCivil`, con `maxPasajeros` y que solo operan en `Aeropuerto(nombre, pais, ciudad)`) y aeronaves militares (`AvionMilitar`, con un array `String[] armamento` y que solo operan en `BaseMilitar(nombre)`).
   - Un `Vuelo` asocia una aeronave que despega de una instalación de origen y aterriza en una de destino durante un tiempo medido en segundos (validando que la aeronave pueda operar en ambas instalaciones).
2. **Motor de Videojuego (`Escenario`):**
   - Necesitamos una clase `Escenario` que herede de una clase gráfica `Component` (que le proporciona el método `paint()`) y que además ofrezca a cualquier videojuego el contrato `insertaPersonaje(Personaje p)`. Justifica por qué `Jugable` debe ser una **interfaz** (dado que `Escenario` ya gasta su única herencia con `extends Component`).

<details>
<summary>💡 Ver Solución Comentada</summary>

**Justificación arquitectónica (`Jugable` como interfaz):** En Java existe **herencia simple de clases**: como `Escenario` ya extiende `Component` (`extends Component`), no podría heredar de una segunda clase base. Declarar `Jugable` como `interface` permite que `Escenario` herede el comportamiento gráfico de `Component` y simultáneamente firme el contrato `implements Jugable`.

```java
import java.util.Arrays;

public class Reto05AeronavesYVideojuego {

    // 1. Dominio Aeronáutico (sin genéricos: polimorfismo + instanceof)
    public static abstract class InstalacionAerea {
        protected final String nombre;
        public InstalacionAerea(String nombre) { this.nombre = nombre; }
        public String getNombre() { return this.nombre; }
    }

    public static class Aeropuerto extends InstalacionAerea {
        private final String pais;
        private final String ciudad;

        public Aeropuerto(String nombre, String pais, String ciudad) {
            super(nombre);
            this.pais = pais;
            this.ciudad = ciudad;
        }

        public String getPais() { return this.pais; }
        public String getCiudad() { return this.ciudad; }
    }

    public static class BaseMilitar extends InstalacionAerea {
        public BaseMilitar(String nombre) { super(nombre); }
    }

    public static abstract class Aeronave {
        protected final String codigo;

        public Aeronave(String codigo) { this.codigo = codigo; }

        public abstract boolean puedeOperarEn(InstalacionAerea instalacion);

        public void despegar(InstalacionAerea origen) {
            if (!puedeOperarEn(origen)) {
                throw new IllegalArgumentException(this.codigo + " no está autorizada en " + origen.getNombre());
            }
            System.out.println("🛫 Aeronave " + this.codigo + " despega desde " + origen.getNombre());
        }

        public void aterrizar(InstalacionAerea destino) {
            if (!puedeOperarEn(destino)) {
                throw new IllegalArgumentException(this.codigo + " no está autorizada en " + destino.getNombre());
            }
            System.out.println("🛬 Aeronave " + this.codigo + " aterriza en " + destino.getNombre());
        }
    }

    public static class AvionCivil extends Aeronave {
        private final int maxPasajeros;

        public AvionCivil(String codigo, int maxPasajeros) {
            super(codigo);
            this.maxPasajeros = maxPasajeros;
        }

        public int getMaxPasajeros() { return this.maxPasajeros; }

        @Override
        public boolean puedeOperarEn(InstalacionAerea instalacion) {
            return instalacion instanceof Aeropuerto;
        }
    }

    public static class AvionMilitar extends Aeronave {
        private final String[] armamento;

        public AvionMilitar(String codigo, String[] armamento) {
            super(codigo);
            this.armamento = (armamento != null) ? Arrays.copyOf(armamento, armamento.length) : new String[0];
        }

        public String[] getArmamento() {
            return Arrays.copyOf(this.armamento, this.armamento.length);
        }

        @Override
        public boolean puedeOperarEn(InstalacionAerea instalacion) {
            return instalacion instanceof BaseMilitar;
        }
    }

    public static class Vuelo {
        private final Aeronave aeronave;
        private final InstalacionAerea origen;
        private final InstalacionAerea destino;
        private final long duracionSegundos;

        public Vuelo(Aeronave aeronave, InstalacionAerea origen, InstalacionAerea destino, long duracionSegundos) {
            this.aeronave = aeronave;
            this.origen = origen;
            this.destino = destino;
            this.duracionSegundos = duracionSegundos;
        }

        public void ejecutarVuelo() {
            this.aeronave.despegar(this.origen);
            System.out.println("   ⏱️ Volando durante " + this.duracionSegundos + " segundos...");
            this.aeronave.aterrizar(this.destino);
        }
    }

    // 2. Arquitectura del Escenario de Videojuego
    public record Personaje(String nombre, int x, int y) {}

    public static class Component {
        public void paint() {
            System.out.println("[Component] Renderizando lienzo base...");
        }
    }

    public interface Jugable {
        void insertaPersonaje(Personaje p);
    }

    public static class Escenario extends Component implements Jugable {
        private final Personaje[] personajes = new Personaje[20];
        private int numPersonajes = 0;

        @Override
        public void insertaPersonaje(Personaje p) {
            if (p != null && this.numPersonajes < this.personajes.length) {
                this.personajes[this.numPersonajes++] = p;
            }
        }

        @Override
        public void paint() {
            super.paint();
            for (int i = 0; i < this.numPersonajes; i++) {
                Personaje p = this.personajes[i];
                System.out.println("  🎮 Dibujando a " + p.nombre() + " en (" + p.x() + ", " + p.y() + ")");
            }
        }
    }

    public static void main(String[] args) {
        Aeropuerto vlc = new Aeropuerto("Manises", "España", "Valencia");
        Aeropuerto mad = new Aeropuerto("Barajas", "España", "Madrid");
        AvionCivil iberia = new AvionCivil("IB-8900", 180);

        Vuelo vueloComercial = new Vuelo(iberia, vlc, mad, 2700);
        vueloComercial.ejecutarVuelo();

        System.out.println();
        Escenario nivel1 = new Escenario();
        nivel1.insertaPersonaje(new Personaje("Caballero", 10, 20));
        nivel1.insertaPersonaje(new Personaje("Dragón", 80, 50));
        nivel1.paint();
    }
}
```
</details>

---

### Reto 6: Pasarela Financiera con Jerarquías Selladas (`sealed`), *Pattern Matching* y *Currying* Funcional

#### Contexto y Planteamiento
Diseña una pasarela de pagos moderna utilizando jerarquías selladas, `records` y programación funcional:
1. Declara una interfaz sellada **`sealed interface MedioPago permits PagoTarjeta, TransferenciaSEPA, PagoCripto`** implementada por tres `records` inmutables.
2. Implementa una función **currificada** `Function<Double, DoubleUnaryOperator> generadorComision = porcentaje -> (importe -> importe * (porcentaje / 100.0))` para preconfigurar calculadoras de comisión según el canal de pago.
3. Procesa un array `MedioPago[] transacciones` utilizando **`instanceof` con Pattern Matching** (estudiado en §6.4) para calcular la comisión de cada medio de pago y liquidar el importe total.

<details>
<summary>💡 Ver Solución Comentada</summary>

```java
import java.util.function.DoubleUnaryOperator;
import java.util.function.Function;

public class Reto06PasarelaSelladaFuncional {

    // 1. Jerarquía cerrada con sealed interface y records
    public sealed interface MedioPago permits PagoTarjeta, TransferenciaSEPA, PagoCripto {
        double importe();
    }

    public record PagoTarjeta(String ultimos4Digitos, double importe, boolean internacional) implements MedioPago {}
    public record TransferenciaSEPA(String ibanDestino, double importe, boolean inmediata) implements MedioPago {}
    public record PagoCripto(String redBlockchain, double importe) implements MedioPago {}

    public static void main(String[] args) {
        // 2. Currying funcional: Fijamos el porcentaje y obtenemos operadores especializados
        Function<Double, DoubleUnaryOperator> generadorComision =
                porcentaje -> (importe -> importe * (porcentaje / 100.0));

        DoubleUnaryOperator comisionTarjetaNac  = generadorComision.apply(0.5); // 0.5%
        DoubleUnaryOperator comisionTarjetaInt  = generadorComision.apply(2.5); // 2.5%
        DoubleUnaryOperator comisionCripto      = generadorComision.apply(1.2); // 1.2%

        MedioPago[] transacciones = {
            new PagoTarjeta("4591", 200.0, false),
            new PagoTarjeta("8832", 500.0, true),
            new TransferenciaSEPA("ES9121000418450200051332", 1500.0, false),
            new TransferenciaSEPA("ES9121000418450200051332", 300.0, true),
            new PagoCripto("Ethereum-L2", 1000.0)
        };

        System.out.println("=== LIQUIDACIÓN POLIMÓRFICA Y FUNCIONAL DE PAGOS ===");
        for (MedioPago pago : transacciones) {
            // 3. Pattern Matching con instanceof sobre jerarquía sellada
            double comision = 0.0;
            if (pago instanceof PagoTarjeta t) {
                comision = t.internacional()
                        ? comisionTarjetaInt.applyAsDouble(t.importe())
                        : comisionTarjetaNac.applyAsDouble(t.importe());
            } else if (pago instanceof TransferenciaSEPA s) {
                comision = s.inmediata() ? 1.50 : 0.00;
            } else if (pago instanceof PagoCripto c) {
                comision = comisionCripto.applyAsDouble(c.importe());
            }

            System.out.printf(" -> %-58s | Comisión: %5.2f € | Total: %7.2f €%n",
                    pago, comision, pago.importe() + comision);
        }
    }
}
```
</details>

---

### Reto 7: Motor de Promociones y Descuentos con Composición Funcional (`Predicate` y `UnaryOperator`)

#### Contexto y Planteamiento
En el diseño de plataformas de comercio electrónico modernas, las promociones comerciales cambian constantemente (rebajas de temporada, descuentos por volumen, cupones VIP, promociones 2x1). Programar estas reglas mediante extensas cadenas de `if-else` en una sola clase rompe el principio de responsabilidad única y genera un código rígido y difícil de mantener.

Diseña un **motor funcional de promociones y descuentos desacoplado**:
1. Modela las entidades del dominio:
   - `records` inmutables: `Articulo(String id, String nombre, double precioUnitario, String categoria)`, `LineaPedido(Articulo articulo, int cantidad)` con método `subtotal()` (`precioUnitario * cantidad`), y `Cliente(String id, String nombre, boolean esVip)`.
   - Clase `Pedido` con `id`, `cliente`, un array `LineaPedido[] lineas` (con contador `numLineas`) y métodos para consultar:
     - `calcularImporteBruto()`: suma de subtotales.
     - `contarArticulosTotales()`: suma de unidades de todas las líneas.
     - `tieneCategoria(String categoria)`: determina si alguna línea contiene artículos de esa categoría.
2. Clase `ReglaPromocion`:
   - Representa una oferta comercial definida por su `nombre` (`String`), una condición booleana de aplicabilidad (`Predicate<Pedido>`) y un cálculo de descuento funcional (`UnaryOperator<Double>`).
   - Método `public double aplicar(Pedido p, double totalActual)`: si la condición se cumple, aplica el operador de descuento sobre `totalActual`; de lo contrario, devuelve `totalActual` sin cambios.
3. Clase `MotorPromociones`:
   - Mantiene un array `ReglaPromocion[] reglas` con contador `numReglas`.
   - Permite registrar reglas comerciales independientes y componer condiciones mediante `.and()` / `.or()` de `Predicate` y encadenar transformaciones con `.andThen()`.
   - Método `public double liquidarPedido(Pedido pedido)`: aplica secuencialmente todas las reglas activas acumulando los descuentos autorizados y mostrando un desglose legible.

:::tip[Pista Funcional]
Utiliza `UnaryOperator<Double>` (que extiende de `Function<Double, Double>`) para modelar reducciones como:
`importe -> importe * 0.90` (descuento del 10%) o `importe -> importe - 15.0`.
:::

<details>
<summary>💡 Ver Solución Comentada en Java 25 LTS</summary>

```java
import java.util.Arrays;
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.function.UnaryOperator;

public class Reto07MotorPromociones {

    public record Articulo(String id, String nombre, double precioUnitario, String categoria) {}
    public record LineaPedido(Articulo articulo, int cantidad) {
        public double subtotal() { return articulo.precioUnitario() * cantidad; }
    }
    public record Cliente(String id, String nombre, boolean esVip) {}

    public static class Pedido {
        private final String id;
        private final Cliente cliente;
        private final LineaPedido[] lineas;
        private int numLineas;

        public Pedido(String id, Cliente cliente) {
            this.id = id;
            this.cliente = cliente;
            this.lineas = new LineaPedido[20];
            this.numLineas = 0;
        }

        public boolean agregarLinea(Articulo a, int cantidad) {
            if (a == null || cantidad <= 0 || this.numLineas >= this.lineas.length) return false;
            this.lineas[this.numLineas++] = new LineaPedido(a, cantidad);
            return true;
        }

        public double calcularImporteBruto() {
            double total = 0.0;
            for (int i = 0; i < this.numLineas; i++) total += this.lineas[i].subtotal();
            return total;
        }

        public int contarArticulosTotales() {
            int count = 0;
            for (int i = 0; i < this.numLineas; i++) count += this.lineas[i].cantidad();
            return count;
        }

        public boolean tieneCategoria(String cat) {
            for (int i = 0; i < this.numLineas; i++) {
                if (this.lineas[i].articulo().categoria().equalsIgnoreCase(cat)) return true;
            }
            return false;
        }

        public String getId() { return id; }
        public Cliente getCliente() { return cliente; }
        public LineaPedido[] getLineas() { return Arrays.copyOf(this.lineas, this.numLineas); }
    }

    public static class ReglaPromocion {
        private final String nombre;
        private final Predicate<Pedido> condicion;
        private final UnaryOperator<Double> operadorDescuento;

        public ReglaPromocion(String nombre, Predicate<Pedido> condicion, UnaryOperator<Double> operadorDescuento) {
            this.nombre = nombre;
            this.condicion = condicion;
            this.operadorDescuento = operadorDescuento;
        }

        public double aplicar(Pedido pedido, double importeActual) {
            if (condicion.test(pedido)) {
                double nuevoImporte = operadorDescuento.apply(importeActual);
                double ahorro = importeActual - nuevoImporte;
                System.out.printf("   [+] Aplicada promo '%s' -> Ahorro: %.2f €%n", nombre, ahorro);
                return nuevoImporte;
            }
            return importeActual;
        }

        public String getNombre() { return nombre; }
    }

    public static class MotorPromociones {
        private final ReglaPromocion[] reglas = new ReglaPromocion[20];
        private int numReglas = 0;

        public void registrarRegla(ReglaPromocion regla) {
            if (regla != null && this.numReglas < this.reglas.length) {
                this.reglas[this.numReglas++] = regla;
            }
        }

        public double liquidarPedido(Pedido pedido) {
            double importeBruto = pedido.calcularImporteBruto();
            System.out.printf("%n=== LIQUIDANDO PEDIDO %s (Cliente: %s) ===%n", pedido.getId(), pedido.getCliente().nombre());
            System.out.printf("Importe bruto inicial: %.2f € (Total artículos: %d)%n", importeBruto, pedido.contarArticulosTotales());

            double importeNeto = importeBruto;
            for (int i = 0; i < this.numReglas; i++) {
                importeNeto = this.reglas[i].aplicar(pedido, importeNeto);
            }

            System.out.printf(">>> Total final a pagar: %.2f € (Ahorro total: %.2f €)%n",
                    importeNeto, importeBruto - importeNeto);
            return importeNeto;
        }
    }

    public static void main(String[] args) {
        MotorPromociones motor = new MotorPromociones();

        // Predicados reutilizables para componer reglas con .and() y .or()
        Predicate<Pedido> esVip = p -> p.getCliente().esVip();
        Predicate<Pedido> supera100 = p -> p.calcularImporteBruto() > 100.0;
        Predicate<Pedido> packVolumen = p -> p.contarArticulosTotales() > 5;
        Predicate<Pedido> llevaPerifericos = p -> p.tieneCategoria("Periféricos");

        // Composición de operadores con andThen (10% descuento + 5€ extra)
        Function<Double, Double> desc10 = importe -> importe * 0.90;
        Function<Double, Double> menos5 = importe -> Math.max(0.0, importe - 5.0);
        UnaryOperator<Double> promoVipCompuesta = x -> desc10.andThen(menos5).apply(x);

        // Regla 1 (compuesta con .and() y .andThen()): VIP que además compra Periféricos
        motor.registrarRegla(new ReglaPromocion(
                "VIP + Periféricos (10% y -5€)",
                esVip.and(llevaPerifericos),
                promoVipCompuesta
        ));

        // Regla 2 (compuesta con .or()): Supera 100€ o lleva más de 5 artículos
        motor.registrarRegla(new ReglaPromocion(
                "Bono Volumen o >100€ (-15€)",
                supera100.or(packVolumen),
                importe -> Math.max(0.0, importe - 15.0)
        ));

        // Artículos de prueba
        Articulo teclado = new Articulo("A1", "Teclado Mecánico", 60.0, "Periféricos");
        Articulo raton   = new Articulo("A2", "Ratón Gaming", 30.0, "Periféricos");
        Articulo cable   = new Articulo("A3", "Cable USB-C", 5.0, "Accesorios");

        // Pedido 1: Cliente VIP que gasta 165€ con 6 artículos
        Cliente vip = new Cliente("C1", "Elena Morales", true);
        Pedido pedido1 = new Pedido("PED-2025-01", vip);
        pedido1.agregarLinea(teclado, 2); // 120€
        pedido1.agregarLinea(raton, 1);   // 30€
        pedido1.agregarLinea(cable, 3);   // 15€ -> Total 165€ (6 artículos)

        motor.liquidarPedido(pedido1);

        // Pedido 2: Cliente estándar con compra pequeña
        Cliente normal = new Cliente("C2", "Marcos Ruiz", false);
        Pedido pedido2 = new Pedido("PED-2025-02", normal);
        pedido2.agregarLinea(raton, 1); // 30€
        pedido2.agregarLinea(cable, 1); // 5€ -> Total 35€ (2 artículos)

        motor.liquidarPedido(pedido2);
    }
}
```
</details>

---

### Reto 8: Simulador de Combate Táctico por Turnos (RPG) con Jerarquías Polimórficas e Interfaces de Acción

#### Contexto y Planteamiento
En el desarrollo de videojuegos y motores de simulación, la Programación Orientada a Objetos combinada con polimorfismo dinámico es el estándar indiscutible. Permite incorporar nuevos tipos de héroes o criaturas sin alterar la lógica del bucle principal de batalla.

Diseña un **simulador de combate táctico por turnos** aplicando herencia, clases abstractas, interfaces de habilidad y ligadura dinámica:
1. **Clase Abstracta `Personaje`:**
   - Atributos protegidos: `nombre` (`String`), `puntosVida` (`int`), `vidaMaxima` (`int`), `ataqueBase` (`int`) y `defensaBase` (`int`).
   - Constructor canónico que inicialice y valide los atributos (`vidaMaxima` no puede ser inferior a `1`; en caso contrario lanza `IllegalArgumentException`).
   - Métodos concretos:
     - `public boolean estaVivo()`: devuelve `puntosVida > 0`.
     - `public void recibirDanio(int danioBruto)`: resta `Math.max(1, danioBruto - defensaBase)` a los puntos de vida (sin permitir valores negativos).
     - `public void curar(int puntos)`: suma vida sin sobrepasar `vidaMaxima`.
   - Método abstracto:
     - `public abstract void ejecutarTurno(Personaje[] aliados, Personaje[] enemigos);`
2. **Interfaces de Habilidades:**
   - `interface Magico`: declara métodos `int getMana()`, `void consumirMana(int coste)` y `void recargarMana(int cantidad)`.
   - `interface Sanador`: declara método `void aplicarCuracion(Personaje objetivo)`.
3. **Subclases Concretas de Personajes:**
   - **`Guerrero` (`extends Personaje`):** Ataca al enemigo vivo con mayor vida. Si la vida del guerrero está por debajo del 40% de su vida máxima, entra en *modo furia* multiplicando su ataque por `1.5`.
   - **`Mago` (`extends Personaje implements Magico`):** Posee `mana` (máximo `100`). Si tiene al menos `30` puntos de maná, lanza una *Explosión Arcana* que daña a **todos los enemigos vivos** por igual (`40` de daño bruto) consumiendo `30` de maná. Si no tiene maná suficiente, realiza un ataque físico débil (`ataqueBase / 2`) al primer enemigo vivo y recarga `15` de maná.
   - **`Clerigo` (`extends Personaje implements Magico, Sanador`):** Posee `mana` (máximo `80`). En su turno, busca al aliado vivo con menor porcentaje de salud. Si tiene menos del 70% de vida y el clérigo tiene maná (`>= 25`), lo cura consumiendo `25` de maná. De lo contrario, ataca al enemigo vivo con menor vida.
4. **Clase `MotorBatalla`:**
   - Contiene dos bandos: `Personaje[] equipoAzul` y `Personaje[] equipoRojo`.
   - Método `public void simularCombate()`: ejecuta rondas de combate por turnos en bucle. En cada ronda, todos los personajes vivos de ambos bandos ejecutan su turno polimórficamente (`p.ejecutarTurno(...)`). La batalla concluye cuando uno de los dos equipos queda completamente fuera de combate.

:::tip[Pista Polimórfica]
En el bucle de batalla, la clase `MotorBatalla` nunca debe preguntar con `instanceof` qué tipo de personaje es: simplemente invoca `p.ejecutarTurno(aliados, enemigos)`. La **ligadura dinámica** de Java se encarga de ejecutar la estrategia específica de cada clase concreta.
:::

<details>
<summary>💡 Ver Solución Comentada en Java 25 LTS</summary>

```java
public class Reto08CombateTacticoRPG {

    // 1. CLASE ABSTRACTA BASE
    public static abstract class Personaje {
        protected final String nombre;
        protected int puntosVida;
        protected final int vidaMaxima;
        protected int ataqueBase;
        protected int defensaBase;

        public Personaje(String nombre, int vidaMaxima, int ataqueBase, int defensaBase) {
            if (vidaMaxima < 1) {
                throw new IllegalArgumentException("La vida máxima debe ser al menos 1.");
            }
            this.nombre = nombre;
            this.vidaMaxima = vidaMaxima;
            this.puntosVida = vidaMaxima;
            this.ataqueBase = ataqueBase;
            this.defensaBase = defensaBase;
        }

        public boolean estaVivo() { return this.puntosVida > 0; }

        public void recibirDanio(int danioBruto) {
            int danioReal = Math.max(1, danioBruto - this.defensaBase);
            this.puntosVida = Math.max(0, this.puntosVida - danioReal);
            System.out.printf("   [!] %s recibe %d de daño (Vida restante: %d/%d)%n",
                    this.nombre, danioReal, this.puntosVida, this.vidaMaxima);
        }

        public void curar(int puntos) {
            if (!estaVivo()) return;
            this.puntosVida = Math.min(this.vidaMaxima, this.puntosVida + puntos);
            System.out.printf("   [+] %s es curado con %d PV (Vida: %d/%d)%n",
                    this.nombre, puntos, this.puntosVida, this.vidaMaxima);
        }

        public double porcentajeVida() {
            return (double) this.puntosVida / this.vidaMaxima;
        }

        public String getNombre() { return nombre; }
        public int getPuntosVida() { return puntosVida; }

        // MÉTODO ABSTRACTO POLIMÓRFICO
        public abstract void ejecutarTurno(Personaje[] aliados, Personaje[] enemigos);

        @Override
        public String toString() {
            return String.format("%s [%d/%d PV]", nombre, puntosVida, vidaMaxima);
        }
    }

    // 2. INTERFACES DE HABILIDAD
    public interface Magico {
        int getMana();
        void consumirMana(int coste);
        void recargarMana(int cantidad);
    }

    public interface Sanador {
        void aplicarCuracion(Personaje objetivo);
    }

    // 3. SUBCLASES CONCRETAS

    // Guerrero: Ataca al enemigo vivo con más vida; modo furia si vida < 40%
    public static class Guerrero extends Personaje {
        public Guerrero(String nombre) {
            super(nombre, 220, 35, 12);
        }

        @Override
        public void ejecutarTurno(Personaje[] aliados, Personaje[] enemigos) {
            Personaje objetivo = null;
            for (Personaje e : enemigos) {
                if (e.estaVivo() && (objetivo == null || e.getPuntosVida() > objetivo.getPuntosVida())) {
                    objetivo = e;
                }
            }
            if (objetivo == null) return;

            int danio = this.ataqueBase;
            if (porcentajeVida() < 0.40) {
                danio = (int) (danio * 1.5);
                System.out.printf("⚔️ %s entra en ¡MODO FURIA! y ataca con %d puntos a %s%n",
                        this.nombre, danio, objetivo.getNombre());
            } else {
                System.out.printf("⚔️ %s ataca con su espada a %s%n", this.nombre, objetivo.getNombre());
            }
            objetivo.recibirDanio(danio);
        }
    }

    // Mago: Ataque en área si tiene maná (>= 30), o ataque físico débil + recarga 15
    public static class Mago extends Personaje implements Magico {
        private int mana = 100;

        public Mago(String nombre) {
            super(nombre, 120, 20, 5);
        }

        @Override public int getMana() { return mana; }
        @Override public void consumirMana(int c) { this.mana = Math.max(0, this.mana - c); }
        @Override public void recargarMana(int c) { this.mana = Math.min(100, this.mana + c); }

        @Override
        public void ejecutarTurno(Personaje[] aliados, Personaje[] enemigos) {
            if (this.mana >= 30) {
                consumirMana(30);
                System.out.printf("🔮 %s lanza ¡EXPLOSIÓN ARCANA EN ÁREA! (Maná restante: %d)%n", this.nombre, this.mana);
                for (Personaje e : enemigos) {
                    if (e.estaVivo()) e.recibirDanio(40);
                }
            } else {
                Personaje objetivo = null;
                for (Personaje e : enemigos) {
                    if (e.estaVivo()) { objetivo = e; break; }
                }
                recargarMana(15);
                if (objetivo != null) {
                    System.out.printf("🪄 %s sin maná suficiente: ataca débilmente a %s y recarga 15 maná (Maná: %d)%n",
                            this.nombre, objetivo.getNombre(), this.mana);
                    objetivo.recibirDanio(this.ataqueBase / 2);
                }
            }
        }
    }

    // Clérigo: Cura al aliado más herido (< 70%) o ataca al enemigo más débil
    public static class Clerigo extends Personaje implements Magico, Sanador {
        private int mana = 80;

        public Clerigo(String nombre) {
            super(nombre, 160, 18, 8);
        }

        @Override public int getMana() { return mana; }
        @Override public void consumirMana(int c) { this.mana = Math.max(0, this.mana - c); }
        @Override public void recargarMana(int c) { this.mana = Math.min(80, this.mana + c); }

        @Override
        public void aplicarCuracion(Personaje objetivo) {
            consumirMana(25);
            System.out.printf("✨ %s invoca ¡PLEGARIA SAGRADA! sobre %s (Maná restante: %d)%n",
                    this.nombre, objetivo.getNombre(), this.mana);
            objetivo.curar(50);
        }

        @Override
        public void ejecutarTurno(Personaje[] aliados, Personaje[] enemigos) {
            Personaje masHerido = null;
            for (Personaje a : aliados) {
                if (a.estaVivo() && (masHerido == null || a.porcentajeVida() < masHerido.porcentajeVida())) {
                    masHerido = a;
                }
            }

            if (masHerido != null && masHerido.porcentajeVida() < 0.70 && this.mana >= 25) {
                aplicarCuracion(masHerido);
            } else {
                Personaje objetivo = null;
                for (Personaje e : enemigos) {
                    if (e.estaVivo() && (objetivo == null || e.getPuntosVida() < objetivo.getPuntosVida())) {
                        objetivo = e;
                    }
                }
                if (objetivo != null) {
                    System.out.printf("🔨 %s golpea con su maza bendita a %s%n", this.nombre, objetivo.getNombre());
                    objetivo.recibirDanio(this.ataqueBase);
                }
            }
        }
    }

    // 4. MOTOR DE COMBATE POLIMÓRFICO
    public static class MotorBatalla {
        private final Personaje[] equipoAzul;
        private final Personaje[] equipoRojo;

        public MotorBatalla(Personaje[] equipoAzul, Personaje[] equipoRojo) {
            this.equipoAzul = equipoAzul;
            this.equipoRojo = equipoRojo;
        }

        public void simularCombate() {
            int ronda = 1;

            while (haySupervivientes(equipoAzul) && haySupervivientes(equipoRojo)) {
                System.out.printf("%n==================== RONDA %d ====================%n", ronda++);

                // Turno del Equipo Azul
                for (Personaje p : equipoAzul) {
                    if (p.estaVivo() && haySupervivientes(equipoRojo)) {
                        p.ejecutarTurno(equipoAzul, equipoRojo);
                    }
                }

                // Turno del Equipo Rojo
                for (Personaje p : equipoRojo) {
                    if (p.estaVivo() && haySupervivientes(equipoAzul)) {
                        p.ejecutarTurno(equipoRojo, equipoAzul);
                    }
                }
            }

            System.out.println("\n🏁 ================= FIN DE LA BATALLA =================");
            if (haySupervivientes(equipoAzul)) {
                System.out.println("¡VICTORIA DEL EQUIPO AZUL!");
                mostrarSupervivientes(equipoAzul);
            } else {
                System.out.println("¡VICTORIA DEL EQUIPO ROJO!");
                mostrarSupervivientes(equipoRojo);
            }
        }

        private static boolean haySupervivientes(Personaje[] equipo) {
            for (Personaje p : equipo) {
                if (p.estaVivo()) return true;
            }
            return false;
        }

        private static void mostrarSupervivientes(Personaje[] equipo) {
            System.out.print("Supervivientes:");
            for (Personaje p : equipo) {
                if (p.estaVivo()) System.out.print(" " + p);
            }
            System.out.println();
        }
    }

    public static void main(String[] args) {
        Personaje[] equipoAzul = {
            new Guerrero("Arthas (Guerrero)"),
            new Mago("Jaina (Maga)"),
            new Clerigo("Anduin (Clérigo)")
        };

        Personaje[] equipoRojo = {
            new Guerrero("Grommash (Orco Guerrero)"),
            new Mago("Guldan (Brujo Mago)"),
            new Guerrero("Varok (Orco Berserker)")
        };

        MotorBatalla batalla = new MotorBatalla(equipoAzul, equipoRojo);
        batalla.simularCombate();
    }
}
```
</details>

---

## 🏆 Retos Externos Recomendados (CodeWars y Acepta el Reto)

Si quieres seguir entrenando el diseño orientado a objetos avanzado, el polimorfismo con clases abstractas e interfaces y las expresiones lambda en plataformas de programación competitiva, aquí tienes una selección de problemas con pistas de enfoque:

### 1. [CodeWars](https://www.codewars.com/) — Katas de POO Avanzada y Funcional (6 kyu – 5 kyu)

* **Kata recomendada: *PaginationHelper* / *Design a Simple Automaton* (etiqueta `Object-oriented Programming`)**
  * **Pista de diseño:** Separa el estado interno (inmutable siempre que sea posible) de los métodos de consulta y aplica copias defensivas si recibes arrays mutables en el constructor.
* **Kata recomendada: *Playing with Shapes* / *Interactive Dictionary* (etiqueta `Object-oriented Programming`)**
  * **Pista de diseño:** Crea una clase abstracta base `Figura` con un método abstracto `double area()` y subclases concretas (`Circulo`, `Rectangulo`, `Triangulo`), almacenándolas en un array polimórfico `Figura[]` para procesarlas con ligadura dinámica sin `if/else` de tipos.
* **Kata recomendada: *Currying vs. Partial Application* / *Function Composition* (etiqueta `Functional Programming`)**
  * **Pista de diseño:** Encadena predicados con `Predicate.and(...)` y `Predicate.or(...)`, y combina transformaciones con `Function.andThen(...)` / `Function.compose(...)` sin mutar el array original.

### 2. [Acepta el Reto](https://www.aceptaelreto.com/) — Modelado de Entidades y Simulación con Jerarquías

* **Problema 141 — *Paréntesis balanceados* / Problemas de simulación de tableros y vehículos**
  * **Pista de diseño:** Modela los elementos del dominio mediante una jerarquía de clases o interfaz común (por ejemplo, `ElementoTablero` o `ReglaValidacion` funcional con `Predicate<String>`) y trabaja con arrays de objetos encapsulados dentro de una clase gestora.
* **Problema 245 — *Los Dalton* / Problemas de validación de series**
  * **Pista de diseño:** Encapsula la lógica de comprobación en interfaces funcionales (`BiPredicate<Long, Long>`) para reutilizar el mismo motor de recorrido de arrays tanto para comprobar orden estrictamente creciente como estrictamente decreciente.

---

:::note[Volver a la Unidad 5]
Puedes repasar todos los fundamentos teóricos en la [Unidad 5: Programación orientada a objetos avanzada](/ProgramacionDAM/ud05/).
:::

