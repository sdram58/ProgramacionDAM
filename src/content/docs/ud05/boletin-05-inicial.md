---
title: "Boletín 5.1: Ejercicios Iniciales — Composición, Herencia, Interfaces y Clases Anidadas"
description: "13 ejercicios propuestos paso a paso sobre composición segura, constructores de copia, herencia con super, clases abstractas, interfaces, polimorfismo, jerarquías selladas y clases anidadas en Java 25 LTS."
---

En este primer boletín práctico de la **Unidad 5: Programación orientada a objetos avanzada** pondrás en práctica los pilares del diseño multiclase: la protección del encapsulamiento en objetos compuestos, la herencia con `extends` y `super`, las clases abstractas, las interfaces, el polimorfismo con `instanceof`, las jerarquías selladas (`sealed`) y las clases anidadas.

---

### Ejercicio 1: Composición Segura con `Punto2D` y `Rectangulo`

1. Define la clase mutable `Punto2D` con atributos privados `double x` e `y`, constructor parametrizado, **constructor de copia** (`public Punto2D(Punto2D original)`), getters, setters, sobrescritura de `toString()` con formato `"(x, y)"` e implementación de la interfaz `Cloneable` redefiniendo `public Punto2D clone()`.
2. Define la clase `Rectangulo` usando **composición fuerte** de un objeto `Punto2D vertice` (que representa su esquina superior izquierda) y dos atributos `double ancho` y `alto`.
3. Protege los modificadores de acceso: tanto `getVertice()` como `setVertice(Punto2D v)` deben trabajar con **copias defensivas** (usando el constructor de copia o `clone()`) para que modificar un `Punto2D` desde el exterior jamás altere el interior del `Rectangulo`.
4. Implementa **cinco constructores** en `Rectangulo`:
   - Constructor por defecto: vértice en `(1.0, 1.0)` con anchura `1.0` y altura `1.0`.
   - Constructor con 4 parámetros `(double x1, double y1, double x2, double y2)`: recibe la esquina superior izquierda `(x1, y1)` y la esquina inferior derecha `(x2, y2)` y calcula su anchura y altura.
   - Constructor con 2 puntos `(Punto2D p1, Punto2D p2)`: `p1` es la esquina superior izquierda y `p2` la inferior derecha (recuerda hacer copia defensiva de `p1`).
   - Constructor con 2 dimensiones `(double ancho, double alto)` cuyo vértice se ubique en `(0.0, 0.0)`.
   - Constructor de copia `public Rectangulo(Rectangulo original)`.
5. Añade los métodos `getSuperficie()`, `getPerimetro()` e `isCuadrado()`.

---

### Ejercicio 2: Refactorización de Herencia Errónea a Composición (`Motor` y `Coche`)

Un programador principiante ha escrito el siguiente código para reutilizar el método `encender()` de la clase `Motor` dentro de la clase `Coche`:

```java
public class Motor {
    public void encender() {
        System.out.println("Motor encendido");
    }
}

public class Coche extends Motor {
    public void arrancar() {
        encender();
        System.out.println("Coche en marcha");
    }
}
```

1. Explica razonadamente por qué este diseño viola los principios de la POO (aplica el test *ES-UN* frente a *TIENE-UN*).
2. Refactoriza el código sustituyendo la herencia por una relación de **agregación/composición** donde `Coche` contenga un atributo privado `Motor`, delegando en él la operación de encendido dentro de `arrancar()`.

---

### Ejercicio 3: Relación Todo-Parte en la Gestión de `Empresa` y `Empleado`

Desarrolla una aplicación que gestione los datos de una empresa y su plantilla de trabajadores:
1. **Clase `Empleado`:**
   - Atributos inmutables (`final`): `nombre` (`String`) y `dni` (`String`).
   - Atributos mutables: `sueldoBrutoMensual` (`double`), `edad` (`int`), `telefono` (`String`) y `direccion` (`String`).
   - Constructores: uno con los 3 datos obligatorios (`nombre`, `dni`, `sueldoBrutoMensual`) y otro completo.
   - Método `public double calcularSueldoNetoMensual()`: descuenta del sueldo bruto mensual el porcentaje de IRPF correspondiente a su sueldo bruto anual (`sueldoBrutoMensual × 12`):
     - Bruto anual `< 12.000 €` → **20 %** de IRPF.
     - Bruto anual entre `12.000 €` y `25.000 €` (incluidos) → **30 %** de IRPF.
     - Bruto anual `> 25.000 €` → **40 %** de IRPF.
2. **Clase `Empresa`:**
   - Atributos: `nombre` (`final String`), `cif` (`final String`), `telefono`, `direccion`, un array de empleados `Empleado[] empleados` (con capacidad máxima indicada en el constructor) y un contador `int numEmpleados` que nace en `0`.
   - Métodos para añadir y eliminar empleados (por DNI), listar toda la plantilla, mostrar DNI con sueldo bruto y neto de cada trabajador, y calcular la suma total de sueldos brutos y la suma total de sueldos netos de la empresa.

---

### Ejercicio 4: Auditoría de Seguridad en Composición (`Alumno` y `Evaluacion`)

Observa las siguientes clases de un programa académico:

```java
class Evaluacion {
    private int eval1, eval2, eval3;
    // Constructores, getters y setters...
}

class Alumno {
    private String nombre;
    private Evaluacion e;

    public Alumno(String nombre, Evaluacion e) {
        this.nombre = nombre;
        this.e = e;
    }

    public Evaluacion getEvaluacion() { return e; }
    public void setEvaluacion(Evaluacion e) { this.e = e; }
}
```

1. ¿Qué ocurre si desde el método `main` alguien ejecuta `alumno.getEvaluacion().setEval1(10)` o modifica el objeto `Evaluacion` que pasó al constructor? ¿Se está respetando la composición fuerte?
2. Reescribe ambas clases implementando un **constructor de copia** y el método **`clone()`** en `Evaluacion`, y modifica el constructor, getter y setter de `Alumno` para blindar el encapsulamiento.

---

### Ejercicio 5: Jerarquía `Persona`, `Alumno` y `Profesor` con `super(...)`

1. Crea la superclase `Persona` con atributos `protected String nombre` y `protected LocalDate nace`, constructor parametrizado, getters, setters y un método `public void mostrar()` que imprima sus datos personales formateados.
2. Crea las subclases `Alumno` (añade `String grupo` y `double notaMedia`) y `Profesor` (añade `String especialidad` y `double salario`).
3. Sobrescribe con `@Override` el método `getNombre()` en ambas subclases para que devuelva `"Alumno: " + nombre` y `"Profesor: " + nombre` respectivamente.
4. Sobrescribe el método `mostrar()` en `Alumno` y en `Profesor` invocando primero a **`super.mostrar()`** para reutilizar el código del padre antes de imprimir los atributos específicos.
5. Añade en `Profesor` un constructor adicional `public Profesor(String nombre, String especialidad, double salario)` que asigne automáticamente la fecha actual (`LocalDate.now()`) al atributo `nace` del padre invocando a un método privado y estático `private static LocalDate fechaHoy()` dentro de los paréntesis de `super(nombre, fechaHoy())` (imprimiendo mensajes por consola para observar el orden exacto de ejecución).

---

### Ejercicio 6: Ampliación de Comportamiento con `super` (`Mascota` y `Perro`)

1. Diseña la clase `Mascota` con los atributos `protected int numPatas`, `protected String nombre`, `protected String voz` y `protected double peso`:
   - Constructor con todos los atributos, getters y setters (excepto `peso`, que solo tendrá getter).
   - Sobrescribe `toString()` para devolver `"nombre numPatas voz peso"`.
   - Método `public void come(double cantidad)`: incrementa el peso en `cantidad` (si es positiva).
   - Método `public boolean juega(double minutos)`: reduce el peso de la mascota en `minutos / 2.0` **únicamente si tras el ejercicio el peso sigue siendo estrictamente mayor que `0`**, devolviendo `true`. Si jugar ese tiempo dejase su peso en `0` o negativo, no modifica el peso y devuelve `false`.
2. Crea la subclase `Perro` que extienda a `Mascota`:
   - Añade el atributo `private String color` e invoca a `super(...)` en su constructor.
   - Sobrescribe `juega(double minutos)` apoyándote en `super`: si al intentar jugar con `super.juega(minutos)` devuelve `false` (porque no tiene peso suficiente), el perro primero comerá una cantidad igual a `minutos - 1` y acto seguido volverá a jugar durante `minutos / 2.0` invocando a `super`.

---

### Ejercicio 7: Clase Abstracta `Figura2D` y Polimorfismo Geométrico

1. Crea la clase abstracta `Figura2D` con atributos `protected int x, y` (posición en el plano), constructor, getters/setters y dos métodos abstractos: `public abstract double perimetro()` y `public abstract double area()`.
2. Crea tres subclases concretas que extiendan a `Figura2D`:
   - `Rectangulo2D` (con `ancho` y `alto`).
   - `TrianguloEquilatero2D` (con `lado`).
   - `Circulo2D` (con `radio`).
3. En una clase principal, almacena instancias de las tres subclases en un array polimórfico `Figura2D[]` y recórrelo mostrando el área y perímetro de cada figura mediante ligadura dinámica.

---

### Ejercicio 8: Interfaz `iFigura2D` y Escalado Polimórfico

1. Declara la interfaz `iFigura2D` con los métodos:
   - `double perimetro()`
   - `double area()`
   - `void escalar(double escala)`: multiplica las dimensiones de la figura por `escala` (validando que `escala > 0`).
   - `void imprimir()`: muestra en una sola línea el tipo de figura, sus dimensiones, su perímetro y su área.
2. Implementa la interfaz en cuatro clases: `Cuadrado`, `Rectangulo`, `Triangulo` (de base `ancho` y altura `alto`, isósceles o rectángulo) y `Circulo`.
3. En `ProgramaFiguras`:
   - Crea un array polimórfico `iFigura2D[] figuras` y añade una figura de cada tipo.
   - Imprime todas las figuras.
   - Escala todas las figuras con `escala = 2.0` y vuelve a imprimirlas.
   - Escala todas las figuras con `escala = 0.1` y vuelve a imprimirlas.

---

### Ejercicio 9: Conversión de Objetos (`ClassCastException` e `instanceof` en `Cuento`)

1. En un mismo archivo `Cuento.java`, declara la interfaz `Besable` con el método `void besar()`.
2. Declara las clases `Principe` y `PrincipeAzul extends Principe` (ambas implementan `Besable`), y otra clase independiente `Sapo` que también implemente `Besable`.
3. En el método `main`:
   - Instancia un objeto `Sapo s = new Sapo();`.
   - Dentro de un bloque `try-catch`, intenta realizar un casting forzado de `s` (referenciado como `Besable`) a `(PrincipeAzul)` asignándolo a una variable `Principe`. Captura y muestra la excepción `ClassCastException` que se produce en tiempo de ejecución.
   - A continuación, escribe la comprobación segura utilizando el operador **`instanceof`** (con *Pattern Matching*) para verificar antes del casting si el objeto `Besable` es realmente un `PrincipeAzul` o un `Sapo`.

---

### Ejercicio 10: Interfaces Modernas (`default`, `static`, `private`) y Resolución de Conflictos

1. Define la interfaz **`Notificable`** con:
   - Un método abstracto `String getDestinatario()`.
   - Un método `private String formatearCabecera(String canal)` que devuelva `"[" + canal + " -> " + getDestinatario() + "] "`.
   - Un método `default String enviarResumen(String mensaje)` que devuelva `formatearCabecera("NOTIF") + mensaje`.
   - Un método `static boolean esMensajeValido(String mensaje)` que devuelva `true` si no es nulo ni está en blanco.
2. Define una segunda interfaz **`Auditable`** que declare también un método **`default String enviarResumen(String mensaje)`** (idéntica firma que en `Notificable`) que devuelva `"[AUDITORÍA] " + mensaje`.
3. Crea la clase **`ServicioAlertas implements Notificable, Auditable`** con un atributo `private final String email`:
   - Implementa `getDestinatario()`.
   - Resuelve el conflicto de herencia múltiple sobrescribiendo `enviarResumen(String mensaje)` y combinando ambas implementaciones por defecto mediante `Notificable.super.enviarResumen(mensaje)` y `Auditable.super.enviarResumen(mensaje)`.
4. En el método `main`, valida un mensaje con `Notificable.esMensajeValido(...)` y muestra el resultado de invocar `enviarResumen(...)` sobre una instancia de `ServicioAlertas`.

---

### Ejercicio 11: Jerarquías Selladas (`sealed`, `permits`, `non-sealed`) y Bloqueo con `final`

1. Declara una clase abstracta sellada `public abstract sealed class Envio permits EnvioEstandar, EnvioUrgente, EnvioInternacional` con un atributo `protected final String codigo`, un constructor y el método abstracto `public abstract double calcularCoste(double pesoKg);`.
2. Implementa las tres subclases permitidas aplicando las reglas de herencia sellada de Java 25 LTS:
   - `public final class EnvioEstandar extends Envio`: tarifa fija de `3.50 € + 1.20 € * pesoKg`. Al ser `final`, nadie podrá heredar de ella.
   - `public final class EnvioUrgente extends Envio`: añade un método `public final String getPrioridad()` que devuelva `"24H"` (bloqueado frente a sobrescrituras) y calcula `7.00 € + 2.50 € * pesoKg`.
   - `public non-sealed class EnvioInternacional extends Envio`: añade el atributo `protected String pais` y calcula `15.00 € + 4.00 € * pesoKg`. Al ser `non-sealed`, reabre la jerarquía para permitir subclases como `EnvioAduanero extends EnvioInternacional`.
3. En el `main`, crea un array polimórfico `Envio[]` con los cuatro tipos y muestra el coste de cada uno para `3.0 kg`.

---

### Ejercicio 12: Clases Anidadas Estáticas (`static class`) y Clases Locales

1. Crea la clase `PedidoSimple` con atributo `private final String cliente`.
2. Declara dentro de ella una **clase anidada estática privada** `private static class ValidadorCliente` con el método `static boolean esValido(String nombre)` (comprueba que no sea `null` ni esté en blanco). Úsala en el constructor de `PedidoSimple` para lanzar `IllegalArgumentException` si el cliente es inválido.
3. Declara también una **clase anidada estática pública** `public static class Resumen` con atributos `final String cliente` y `final double total`, instanciándola desde el `main` mediante `new PedidoSimple.Resumen(...)`.
4. Añade en `PedidoSimple` un método `public void imprimirTicket(double importeBase)` que declare en su interior una **clase interna local** `class FormateadorTicket` que acceda tanto al atributo `cliente` de la clase externa como a una variable local efectivamente final `double iva = 0.21` del método.

---

### Ejercicio 13: Múltiples Interfaces y Constantes de Interfaz (`Conectable` y `Actualizable` — Apdo. 5.1)

1. Declara la interfaz `Conectable` con:
   - Una constante `int PUERTO_DEFECTO = 8080;` (recuerda que en una interfaz es implícitamente `public static final`).
   - Dos métodos `void conectar(String red)` y `void desconectar()`.
2. Declara una segunda interfaz `Actualizable` con el método `void instalarActualizacion(String version)`.
3. Crea una clase base `DispositivoBase` con atributo `protected final String nombre` y constructor.
4. Crea la clase `AltavozInteligente extends DispositivoBase implements Conectable, Actualizable`:
   - Añade un atributo `private String versionFirmware`.
   - Implementa obligatoriamente como `public` todos los métodos de ambas interfaces.
   - En `conectar(String red)`, muestra el puerto utilizando `Conectable.PUERTO_DEFECTO`.
5. En el `main`, instancia un `AltavozInteligente`, invoca sus métodos a través de referencias de tipo `Conectable` y `Actualizable` (polimorfismo de interfaces) y muestra la constante `Conectable.PUERTO_DEFECTO`.

---

:::note[¿Necesitas consultar las soluciones?]
Cuando termines de intentarlos por tu cuenta, puedes revisar el código completo comentado en el [Solucionario 5.1: Ejercicios Iniciales Resueltos](/ProgramacionDAM/ud05/boletin-05-inicial-resuelto/).
:::
