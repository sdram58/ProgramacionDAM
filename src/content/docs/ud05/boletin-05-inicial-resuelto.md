---
title: "Solucionario 5.1: Ejercicios Iniciales Resueltos"
description: "Soluciones completas y comentadas de los 13 ejercicios iniciales de la Unidad 5 (POO Avanzada) en Java 25 LTS."
---

A continuación se presentan las soluciones íntegras, comentadas y ejecutables de los **13 ejercicios** del [Boletín 5.1 Inicial](/ProgramacionDAM/ud05/boletin-05-inicial/).

---

### Ejercicio 1: Composición Segura con `Punto2D` y `Rectangulo`

```java
public class Ej01RectanguloSeguro {

    public static class Punto2D implements Cloneable {
        private double x;
        private double y;

        public Punto2D(double x, double y) {
            this.x = x;
            this.y = y;
        }

        // Constructor de copia
        public Punto2D(Punto2D original) {
            if (original == null) {
                throw new IllegalArgumentException("El punto a copiar no puede ser null.");
            }
            this.x = original.x;
            this.y = original.y;
        }

        public double getX() { return this.x; }
        public double getY() { return this.y; }
        public void setX(double x) { this.x = x; }
        public void setY(double y) { this.y = y; }

        @Override
        public Punto2D clone() {
            try {
                return (Punto2D) super.clone();
            } catch (CloneNotSupportedException e) {
                throw new IllegalStateException("Error al clonar Punto2D", e);
            }
        }

        @Override
        public String toString() {
            return String.format("(%.2f, %.2f)", this.x, this.y);
        }
    }

    public static class Rectangulo {
        private Punto2D vertice; // Esquina superior izquierda (composición fuerte)
        private double ancho;
        private double alto;

        // 1. Constructor por defecto: vértice (1.0, 1.0), ancho 1.0 y alto 1.0
        public Rectangulo() {
            this.vertice = new Punto2D(1.0, 1.0);
            this.ancho = 1.0;
            this.alto = 1.0;
        }

        // 2. Constructor con 4 coordenadas (x1, y1) y (x2, y2)
        public Rectangulo(double x1, double y1, double x2, double y2) {
            this.vertice = new Punto2D(x1, y1);
            this.ancho = Math.abs(x2 - x1);
            this.alto = Math.abs(y2 - y1);
        }

        // 3. Constructor con dos Punto2D (copia defensiva de punto1)
        public Rectangulo(Punto2D punto1, Punto2D punto2) {
            this.vertice = new Punto2D(punto1);
            this.ancho = Math.abs(punto2.getX() - punto1.getX());
            this.alto = Math.abs(punto2.getY() - punto1.getY());
        }

        // 4. Constructor con (ancho, alto) y esquina en (0.0, 0.0)
        public Rectangulo(double ancho, double alto) {
            this.vertice = new Punto2D(0.0, 0.0);
            this.ancho = Math.abs(ancho);
            this.alto = Math.abs(alto);
        }

        // 5. Constructor de copia profunda
        public Rectangulo(Rectangulo original) {
            if (original == null) {
                throw new IllegalArgumentException("El rectángulo a copiar no puede ser null.");
            }
            this.vertice = original.vertice.clone();
            this.ancho = original.ancho;
            this.alto = original.alto;
        }

        // Getter seguro: devuelve un clon del vértice para preservar 'private'
        public Punto2D getVertice() {
            return this.vertice.clone();
        }

        // Setter seguro: almacena una copia defensiva del punto recibido
        public void setVertice(Punto2D nuevoVertice) {
            if (nuevoVertice != null) {
                this.vertice = new Punto2D(nuevoVertice);
            }
        }

        public double getSuperficie() {
            return this.ancho * this.alto;
        }

        public double getPerimetro() {
            return 2.0 * (this.ancho + this.alto);
        }

        public boolean isCuadrado() {
            return Math.abs(this.ancho - this.alto) < 1e-9;
        }

        @Override
        public String toString() {
            return String.format("Rectangulo[vértice=%s, ancho=%.2f, alto=%.2f, área=%.2f, cuadrado=%b]",
                    this.vertice, this.ancho, this.alto, getSuperficie(), isCuadrado());
        }
    }

    public static void main(String[] args) {
        Punto2D pExterno = new Punto2D(5.0, 5.0);
        Rectangulo r1 = new Rectangulo(pExterno, new Punto2D(10.0, 10.0));

        // Intentamos alterar pExterno y el punto devuelto por getVertice():
        pExterno.setX(999.0);
        r1.getVertice().setY(-888.0);

        // Comprobamos que r1 permanece inmune gracias a las copias defensivas:
        System.out.println("Rectángulo blindado: " + r1);
    }
}
```

---

### Ejercicio 2: Refactorización de Herencia Errónea a Composición (`Motor` y `Coche`)

#### Justificación Técnica
Aplicando la prueba conceptual de relaciones entre clases:
* **¿Un `Coche` ES UN tipo concreto de `Motor`?** No. Un coche completo no es una especialización de un motor.
* **¿Un `Coche` TIENE UN `Motor`?** Sí. Existe una relación **todo-parte** (composición o agregación). Por tanto, extender `Motor` acopla indebidamente ambas clases y expone en la interfaz pública de `Coche` métodos internos de `Motor` que no deberían invocarse directamente.

```java
public class Ej02CocheComposicion {

    public static class Motor {
        private final String cilindrada;

        public Motor(String cilindrada) {
            this.cilindrada = cilindrada;
        }

        public void encender() {
            System.out.println("Motor (" + this.cilindrada + ") encendido y revolucionando.");
        }
    }

    // ✅ Diseño correcto: Coche TIENE UN Motor (Agregación / Composición)
    public static class Coche {
        private final String modelo;
        private final Motor motor;

        public Coche(String modelo, Motor motor) {
            this.modelo = modelo;
            this.motor = motor;
        }

        public void arrancar() {
            this.motor.encender(); // Delegación en el objeto componente
            System.out.println("Coche " + this.modelo + " en marcha.");
        }
    }

    public static void main(String[] args) {
        Motor motorHibrido = new Motor("1.8L Híbrido");
        Coche miCoche = new Coche("Toyota Corolla", motorHibrido);
        miCoche.arrancar();
    }
}
```

---

### Ejercicio 3: Relación Todo-Parte en la Gestión de `Empresa` y `Empleado`

```java
public class Ej03EmpresaEmpleados {

    public static class Empleado {
        private final String nombre;
        private final String dni;
        private double sueldoBrutoMensual;
        private int edad;
        private String telefono;
        private String direccion;

        public Empleado(String nombre, String dni, double sueldoBrutoMensual) {
            this(nombre, dni, sueldoBrutoMensual, 0, "Sin teléfono", "Sin dirección");
        }

        public Empleado(String nombre, String dni, double sueldoBrutoMensual,
                        int edad, String telefono, String direccion) {
            this.nombre = nombre;
            this.dni = dni;
            this.sueldoBrutoMensual = Math.max(0.0, sueldoBrutoMensual);
            this.edad = edad;
            this.telefono = telefono;
            this.direccion = direccion;
        }

        public String getNombre() { return this.nombre; }
        public String getDni() { return this.dni; }
        public double getSueldoBrutoMensual() { return this.sueldoBrutoMensual; }

        public double calcularPorcentajeIRPF() {
            double brutoAnual = this.sueldoBrutoMensual * 12.0;
            if (brutoAnual < 12_000.0) return 20.0;
            if (brutoAnual <= 25_000.0) return 30.0;
            return 40.0;
        }

        public double calcularSueldoNetoMensual() {
            double irpf = calcularPorcentajeIRPF();
            return this.sueldoBrutoMensual * (1.0 - irpf / 100.0);
        }

        public void imprimir() {
            System.out.printf("Empleado[%s | DNI: %s | Bruto: %.2f € | IRPF: %.0f%% | Neto: %.2f €]%n",
                    this.nombre, this.dni, this.sueldoBrutoMensual,
                    calcularPorcentajeIRPF(), calcularSueldoNetoMensual());
        }
    }

    public static class Empresa {
        private final String nombre;
        private final String cif;
        private String telefono;
        private String direccion;
        private final Empleado[] empleados;
        private int numEmpleados;

        public Empresa(String nombre, String cif, String telefono, String direccion, int capacidadMaxima) {
            this.nombre = nombre;
            this.cif = cif;
            this.telefono = telefono;
            this.direccion = direccion;
            this.empleados = new Empleado[Math.max(1, capacidadMaxima)];
            this.numEmpleados = 0;
        }

        public boolean anadirEmpleado(Empleado e) {
            if (e == null || this.numEmpleados >= this.empleados.length) {
                return false;
            }
            this.empleados[this.numEmpleados++] = e;
            return true;
        }

        public boolean eliminarEmpleadoPorDni(String dni) {
            for (int i = 0; i < this.numEmpleados; i++) {
                if (this.empleados[i].getDni().equalsIgnoreCase(dni)) {
                    for (int j = i; j < this.numEmpleados - 1; j++) {
                        this.empleados[j] = this.empleados[j + 1];
                    }
                    this.empleados[--this.numEmpleados] = null;
                    return true;
                }
            }
            return false;
        }

        public void mostrarEmpleados() {
            System.out.println("=== Plantilla de " + this.nombre + " (" + this.cif + ") ===");
            for (int i = 0; i < this.numEmpleados; i++) {
                this.empleados[i].imprimir();
            }
        }

        public void mostrarResumenSalarial() {
            for (int i = 0; i < this.numEmpleados; i++) {
                Empleado e = this.empleados[i];
                System.out.printf(" - DNI: %s -> Bruto: %.2f € | Neto: %.2f €%n",
                        e.getDni(), e.getSueldoBrutoMensual(), e.calcularSueldoNetoMensual());
            }
        }

        public double calcularTotalSueldosBrutos() {
            double total = 0.0;
            for (int i = 0; i < this.numEmpleados; i++) {
                total += this.empleados[i].getSueldoBrutoMensual();
            }
            return total;
        }

        public double calcularTotalSueldosNetos() {
            double total = 0.0;
            for (int i = 0; i < this.numEmpleados; i++) {
                total += this.empleados[i].calcularSueldoNetoMensual();
            }
            return total;
        }
    }

    public static void main(String[] args) {
        Empresa emp = new Empresa("TechLevante S.L.", "B46123456", "963001122", "Av. del Puerto 40", 10);
        emp.anadirEmpleado(new Empleado("Elena Gómez", "12345678Z", 950.0));   // 11.400€/año -> 20%
        emp.anadirEmpleado(new Empleado("Marcos Sanz", "87654321X", 1600.0));  // 19.200€/año -> 30%
        emp.anadirEmpleado(new Empleado("Lucía Orts", "11223344B", 2800.0));   // 33.600€/año -> 40%

        emp.mostrarEmpleados();
        System.out.printf("Masa salarial bruta mensual: %.2f €%n", emp.calcularTotalSueldosBrutos());
        System.out.printf("Masa salarial neta mensual:  %.2f €%n", emp.calcularTotalSueldosNetos());
    }
}
```

---

### Ejercicio 4: Auditoría de Seguridad en Composición (`Alumno` y `Evaluacion`)

```java
public class Ej04AlumnoEvaluacionSegura {

    public static class Evaluacion implements Cloneable {
        private int eval1, eval2, eval3;

        public Evaluacion(int eval1, int eval2, int eval3) {
            this.eval1 = eval1;
            this.eval2 = eval2;
            this.eval3 = eval3;
        }

        // Constructor de copia
        public Evaluacion(Evaluacion original) {
            if (original == null) {
                throw new IllegalArgumentException("La evaluación a copiar no puede ser null.");
            }
            this.eval1 = original.eval1;
            this.eval2 = original.eval2;
            this.eval3 = original.eval3;
        }

        @Override
        public Evaluacion clone() {
            try {
                return (Evaluacion) super.clone();
            } catch (CloneNotSupportedException ex) {
                throw new IllegalStateException("Error al clonar Evaluacion", ex);
            }
        }

        public double calcularMedia() {
            return (this.eval1 + this.eval2 + this.eval3) / 3.0;
        }

        public void setEval1(int eval1) { this.eval1 = eval1; }

        @Override
        public String toString() {
            return String.format("[%d, %d, %d]", this.eval1, this.eval2, this.eval3);
        }
    }

    public static class Alumno {
        private String nombre;
        private Evaluacion e; // Parte compuesta protegida

        public Alumno(String nombre, Evaluacion e) {
            this.nombre = nombre;
            this.e = (e != null) ? new Evaluacion(e) : new Evaluacion(0, 0, 0);
        }

        // Devuelve copia defensiva con clone()
        public Evaluacion getEvaluacion() {
            return this.e.clone();
        }

        // Almacena copia defensiva con el constructor de copia
        public void setEvaluacion(Evaluacion e) {
            if (e != null) {
                this.e = new Evaluacion(e);
            }
        }

        @Override
        public String toString() {
            return String.format("Alumno: %s | Notas: %s (Media: %.2f)",
                    this.nombre, this.e, this.e.calcularMedia());
        }
    }

    public static void main(String[] args) {
        Evaluacion notasExternas = new Evaluacion(7, 8, 9);
        Alumno al = new Alumno("Pau Ribes", notasExternas);

        // Intentamos sabotear las notas desde fuera:
        notasExternas.setEval1(0);
        al.getEvaluacion().setEval1(1);

        // Las notas del alumno siguen intactas [7, 8, 9]:
        System.out.println(al);
    }
}
```

---

### Ejercicio 5: Jerarquía `Persona`, `Alumno` y `Profesor` con `super(...)`

```java
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;

public class Ej05JerarquiaPersona {

    public static class Persona {
        protected String nombre;
        protected LocalDate nace;

        public Persona(String nombre, LocalDate nace) {
            this.nombre = nombre;
            this.nace = nace;
        }

        public String getNombre() { return this.nombre; }

        public void mostrar() {
            DateTimeFormatter fmt = DateTimeFormatter.ofPattern("dd/MM/yyyy");
            System.out.printf("Nombre: %s | Nacimiento: %s%n",
                    getNombre(), this.nace.format(fmt));
        }
    }

    public static class Alumno extends Persona {
        protected String grupo;
        protected double notaMedia;

        public Alumno(String nombre, LocalDate nace, String grupo, double notaMedia) {
            super(nombre, nace);
            this.grupo = grupo;
            this.notaMedia = notaMedia;
        }

        @Override
        public String getNombre() {
            return "Alumno: " + this.nombre;
        }

        @Override
        public void mostrar() {
            super.mostrar();
            System.out.printf("  -> Grupo: %s | Nota media: %.2f%n", this.grupo, this.notaMedia);
        }
    }

    public static class Profesor extends Persona {
        protected String especialidad;
        protected double salario;

        {
            System.out.println("[Bloque inicializador de instancia en Profesor]");
        }

        public Profesor(String nombre, LocalDate nace, String especialidad, double salario) {
            super(nombre, nace);
            this.especialidad = especialidad;
            this.salario = salario;
        }

        // Constructor que calcula la fecha actual con un método estático antes de super(...)
        public Profesor(String nombre, String especialidad, double salario) {
            super(nombre, obtenerFechaActual());
            System.out.println("[Cuerpo del constructor de Profesor]");
            this.especialidad = especialidad;
            this.salario = salario;
        }

        private static LocalDate obtenerFechaActual() {
            System.out.println("[Método estático obtenerFechaActual() ejecutado antes de super]");
            return LocalDate.now();
        }

        @Override
        public String getNombre() {
            return "Profesor: " + this.nombre;
        }

        @Override
        public void mostrar() {
            super.mostrar();
            System.out.printf("  -> Especialidad: %s | Salario: %.2f €%n", this.especialidad, this.salario);
        }
    }

    public static void main(String[] args) {
        Alumno a = new Alumno("Sara Vidal", LocalDate.of(2004, 5, 14), "1DAM", 8.75);
        Profesor p = new Profesor("José Rosa", "Informática", 2450.00);

        a.mostrar();
        p.mostrar();
    }
}
```

---

### Ejercicio 6: Ampliación de Comportamiento con `super` (`Mascota` y `Perro`)

```java
public class Ej06MascotaSuper {

    public static class Mascota {
        protected int numPatas;
        protected String nombre;
        protected String voz;
        protected double peso;

        public Mascota(int numPatas, String nombre, String voz, double peso) {
            this.numPatas = numPatas;
            this.nombre = nombre;
            this.voz = voz;
            this.peso = Math.max(0.1, peso);
        }

        public double getPeso() { return this.peso; }

        public void come(double cantidad) {
            if (cantidad > 0) {
                this.peso += cantidad;
            }
        }

        public boolean juega(double minutos) {
            double perdida = minutos / 2.0;
            if (this.peso - perdida > 0) {
                this.peso -= perdida;
                return true;
            }
            return false;
        }

        @Override
        public String toString() {
            return String.format("%s %d %s %.2fkg", this.nombre, this.numPatas, this.voz, this.peso);
        }
    }

    public static class Perro extends Mascota {
        private String color;

        public Perro(String nombre, double peso, String color) {
            super(4, nombre, "Guau", peso);
            this.color = color;
        }

        @Override
        public boolean juega(double minutos) {
            // Intentamos jugar normalmente con el método heredado de Mascota:
            if (!super.juega(minutos)) {
                System.out.println(this.nombre + " no tiene energía suficiente: come antes de jugar.");
                super.come(minutos - 1.0);
                return super.juega(minutos / 2.0);
            }
            return true;
        }

        @Override
        public String toString() {
            return super.toString() + " (" + this.color + ")";
        }
    }

    public static void main(String[] args) {
        Perro toby = new Perro("Toby", 3.0, "Canela");
        System.out.println("Estado inicial: " + toby);

        // Si juega 8 minutos perdería 4 kg (3 - 4 <= 0 -> primero come 7 kg y luego juega 4 min)
        toby.juega(8.0);
        System.out.println("Tras jugar 8 min: " + toby);
    }
}
```

---

### Ejercicio 7: Clase Abstracta `Figura2D` y Polimorfismo Geométrico

```java
public class Ej07Figura2DAbstracta {

    public static abstract class Figura2D {
        protected int x, y;

        public Figura2D(int x, int y) {
            this.x = x;
            this.y = y;
        }

        public abstract double perimetro();
        public abstract double area();
    }

    public static class Rectangulo2D extends Figura2D {
        private double ancho, alto;

        public Rectangulo2D(int x, int y, double ancho, double alto) {
            super(x, y);
            this.ancho = ancho;
            this.alto = alto;
        }

        @Override public double perimetro() { return 2.0 * (this.ancho + this.alto); }
        @Override public double area() { return this.ancho * this.alto; }
    }

    public static class TrianguloEquilatero2D extends Figura2D {
        private double lado;

        public TrianguloEquilatero2D(int x, int y, double lado) {
            super(x, y);
            this.lado = lado;
        }

        @Override public double perimetro() { return 3.0 * this.lado; }
        @Override public double area() { return (Math.sqrt(3.0) / 4.0) * this.lado * this.lado; }
    }

    public static class Circulo2D extends Figura2D {
        private double radio;

        public Circulo2D(int x, int y, double radio) {
            super(x, y);
            this.radio = radio;
        }

        @Override public double perimetro() { return 2.0 * Math.PI * this.radio; }
        @Override public double area() { return Math.PI * this.radio * this.radio; }
    }

    public static void main(String[] args) {
        Figura2D[] figuras = {
            new Rectangulo2D(0, 0, 4.0, 5.0),
            new TrianguloEquilatero2D(2, 3, 6.0),
            new Circulo2D(5, 5, 3.0)
        };

        for (Figura2D f : figuras) {
            System.out.printf("%-24s -> Perímetro: %6.2f | Área: %6.2f%n",
                    f.getClass().getSimpleName(), f.perimetro(), f.area());
        }
    }
}
```

---

### Ejercicio 8: Interfaz `iFigura2D` y Escalado Polimórfico

```java
public class Ej08ProgramaFiguras {

    public interface iFigura2D {
        double perimetro();
        double area();
        void escalar(double escala);
        void imprimir();
    }

    public static class Cuadrado implements iFigura2D {
        private double lado;

        public Cuadrado(double lado) { this.lado = lado; }
        @Override public double perimetro() { return 4.0 * this.lado; }
        @Override public double area() { return this.lado * this.lado; }
        @Override public void escalar(double escala) { if (escala > 0) this.lado *= escala; }
        @Override public void imprimir() {
            System.out.printf("Cuadrado[lado=%.2f | P=%.2f | A=%.2f]%n", this.lado, perimetro(), area());
        }
    }

    public static class Rectangulo implements iFigura2D {
        private double ancho, alto;

        public Rectangulo(double ancho, double alto) { this.ancho = ancho; this.alto = alto; }
        @Override public double perimetro() { return 2.0 * (this.ancho + this.alto); }
        @Override public double area() { return this.ancho * this.alto; }
        @Override public void escalar(double escala) {
            if (escala > 0) { this.ancho *= escala; this.alto *= escala; }
        }
        @Override public void imprimir() {
            System.out.printf("Rectángulo[%.2fx%.2f | P=%.2f | A=%.2f]%n",
                    this.ancho, this.alto, perimetro(), area());
        }
    }

    public static class Triangulo implements iFigura2D {
        private double ancho, alto; // Triángulo rectángulo de base 'ancho' y altura 'alto'

        public Triangulo(double ancho, double alto) { this.ancho = ancho; this.alto = alto; }
        @Override public double perimetro() {
            double hipotenusa = Math.hypot(this.ancho, this.alto);
            return this.ancho + this.alto + hipotenusa;
        }
        @Override public double area() { return (this.ancho * this.alto) / 2.0; }
        @Override public void escalar(double escala) {
            if (escala > 0) { this.ancho *= escala; this.alto *= escala; }
        }
        @Override public void imprimir() {
            System.out.printf("Triángulo[base=%.2f, alto=%.2f | P=%.2f | A=%.2f]%n",
                    this.ancho, this.alto, perimetro(), area());
        }
    }

    public static class Circulo implements iFigura2D {
        private double radio;

        public Circulo(double radio) { this.radio = radio; }
        @Override public double perimetro() { return 2.0 * Math.PI * this.radio; }
        @Override public double area() { return Math.PI * this.radio * this.radio; }
        @Override public void escalar(double escala) { if (escala > 0) this.radio *= escala; }
        @Override public void imprimir() {
            System.out.printf("Círculo[radio=%.2f | P=%.2f | A=%.2f]%n", this.radio, perimetro(), area());
        }
    }

    public static void main(String[] args) {
        iFigura2D[] figuras = {
            new Cuadrado(4.0),
            new Rectangulo(5.0, 3.0),
            new Triangulo(3.0, 4.0),
            new Circulo(2.0)
        };

        System.out.println("--- 1. FIGURAS ORIGINALES ---");
        for (iFigura2D f : figuras) f.imprimir();

        System.out.println("\n--- 2. TRAS ESCALAR (x2.0) ---");
        for (iFigura2D f : figuras) { f.escalar(2.0); f.imprimir(); }

        System.out.println("\n--- 3. TRAS ESCALAR (x0.1) ---");
        for (iFigura2D f : figuras) { f.escalar(0.1); f.imprimir(); }
    }
}
```

---

### Ejercicio 9: Conversión de Objetos (`ClassCastException` e `instanceof` en `Cuento`)

```java
public class Cuento {

    interface Besable {
        void besar();
    }

    static class Principe implements Besable {
        @Override
        public void besar() {
            System.out.println("El príncipe sonríe con elegancia.");
        }
    }

    static class PrincipeAzul extends Principe { }

    static class Sapo implements Besable {
        @Override
        public void besar() {
            System.out.println("¡Croac! Sigo siendo un sapo de charca.");
        }
    }

    public static void main(String[] args) {
        Besable personaje = new Sapo();

        // 1. Demostración de ClassCastException al hacer downcasting inválido
        try {
            Principe pa = (PrincipeAzul) personaje;
            pa.besar();
        } catch (ClassCastException ex) {
            System.out.println("⚠️ Excepción capturada: No se puede convertir un Sapo en Príncipe Azul -> "
                    + ex.getMessage());
        }

        // 2. Comprobación segura previa con instanceof y Pattern Matching (Java 25 LTS)
        if (personaje instanceof PrincipeAzul principeConfirmado) {
            principeConfirmado.besar();
        } else {
            System.out.println("✅ Verificación instanceof: 'personaje' no es un PrincipeAzul, evitamos el casting.");
            personaje.besar();
        }
    }
}
```

---

### Ejercicio 10: Interfaces Modernas (`default`, `static`, `private`) y Resolución de Conflictos

```java
public class Ej10InterfacesModernas {

    public interface Notificable {
        String getDestinatario();

        private String formatearCabecera(String canal) {
            return "[" + canal + " -> " + getDestinatario() + "] ";
        }

        default String enviarResumen(String mensaje) {
            return formatearCabecera("NOTIF") + mensaje;
        }

        static boolean esMensajeValido(String mensaje) {
            return mensaje != null && !mensaje.isBlank();
        }
    }

    public interface Auditable {
        default String enviarResumen(String mensaje) {
            return "[AUDITORÍA] " + mensaje;
        }
    }

    public static class ServicioAlertas implements Notificable, Auditable {
        private final String email;

        public ServicioAlertas(String email) {
            this.email = email;
        }

        @Override
        public String getDestinatario() {
            return this.email;
        }

        // Resolución explícita del conflicto entre ambos métodos default
        @Override
        public String enviarResumen(String mensaje) {
            return Notificable.super.enviarResumen(mensaje)
                    + " | "
                    + Auditable.super.enviarResumen(mensaje);
        }
    }

    public static void main(String[] args) {
        String aviso = "Copia de seguridad completada correctamente";
        if (Notificable.esMensajeValido(aviso)) {
            ServicioAlertas servicio = new ServicioAlertas("admin@dam.es");
            System.out.println(servicio.enviarResumen(aviso));
        }
    }
}
```

---

### Ejercicio 11: Jerarquías Selladas (`sealed`, `permits`, `non-sealed`) y Bloqueo con `final`

```java
public class Ej11JerarquiaSellada {

    public static abstract sealed class Envio permits EnvioEstandar, EnvioUrgente, EnvioInternacional {
        protected final String codigo;

        public Envio(String codigo) {
            this.codigo = codigo;
        }

        public String getCodigo() { return this.codigo; }
        public abstract double calcularCoste(double pesoKg);
    }

    public static final class EnvioEstandar extends Envio {
        public EnvioEstandar(String codigo) { super(codigo); }

        @Override
        public double calcularCoste(double pesoKg) {
            return 3.50 + 1.20 * pesoKg;
        }
    }

    public static final class EnvioUrgente extends Envio {
        public EnvioUrgente(String codigo) { super(codigo); }

        public final String getPrioridad() { return "24H"; }

        @Override
        public double calcularCoste(double pesoKg) {
            return 7.00 + 2.50 * pesoKg;
        }
    }

    public static non-sealed class EnvioInternacional extends Envio {
        protected final String pais;

        public EnvioInternacional(String codigo, String pais) {
            super(codigo);
            this.pais = pais;
        }

        @Override
        public double calcularCoste(double pesoKg) {
            return 15.00 + 4.00 * pesoKg;
        }
    }

    // Permitido porque EnvioInternacional se declaró non-sealed
    public static class EnvioAduanero extends EnvioInternacional {
        public EnvioAduanero(String codigo, String pais) { super(codigo, pais); }

        @Override
        public double calcularCoste(double pesoKg) {
            return super.calcularCoste(pesoKg) + 12.00;
        }
    }

    public static void main(String[] args) {
        Envio[] envios = {
            new EnvioEstandar("EST-01"),
            new EnvioUrgente("URG-02"),
            new EnvioInternacional("INT-03", "Francia"),
            new EnvioAduanero("ADU-04", "Japón")
        };

        for (Envio e : envios) {
            System.out.printf("%s (%s) -> Coste 3 kg: %.2f €%n",
                    e.getCodigo(), e.getClass().getSimpleName(), e.calcularCoste(3.0));
        }
    }
}
```

---

### Ejercicio 12: Clases Anidadas Estáticas (`static class`) y Clases Locales

```java
public class Ej12ClasesAnidadas {

    public static class PedidoSimple {
        private final String cliente;

        public PedidoSimple(String cliente) {
            if (!ValidadorCliente.esValido(cliente)) {
                throw new IllegalArgumentException("El nombre del cliente es obligatorio.");
            }
            this.cliente = cliente.trim();
        }

        // Clase anidada estática privada (helper interno)
        private static class ValidadorCliente {
            static boolean esValido(String nombre) {
                return nombre != null && !nombre.isBlank();
            }
        }

        // Clase anidada estática pública (instanciable sin objeto PedidoSimple previo)
        public static class Resumen {
            private final String cliente;
            private final double total;

            public Resumen(String cliente, double total) {
                this.cliente = cliente;
                this.total = total;
            }

            @Override
            public String toString() {
                return String.format("Resumen[cliente=%s, total=%.2f €]", this.cliente, this.total);
            }
        }

        public void imprimirTicket(double importeBase) {
            double iva = 0.21; // Variable local efectivamente final

            // Clase interna local dentro del método
            class FormateadorTicket {
                public void mostrar() {
                    double total = importeBase * (1 + iva);
                    System.out.printf("Ticket para %s -> Base: %.2f € | Total (IVA 21%%): %.2f €%n",
                            cliente, importeBase, total);
                }
            }

            FormateadorTicket formateador = new FormateadorTicket();
            formateador.mostrar();
        }
    }

    public static void main(String[] args) {
        PedidoSimple pedido = new PedidoSimple("Ana Torres");
        pedido.imprimirTicket(100.0);

        PedidoSimple.Resumen resumen = new PedidoSimple.Resumen("Ana Torres", 121.0);
        System.out.println(resumen);
    }
}
```

---

### Ejercicio 13: Múltiples Interfaces y Constantes de Interfaz (`Conectable` y `Actualizable` — Apdo. 5.1)

```java
public class Ej13MultiplesInterfaces {

    public interface Conectable {
        int PUERTO_DEFECTO = 8080; // Implícitamente public static final

        void conectar(String red); // Implícitamente public abstract
        void desconectar();
    }

    public interface Actualizable {
        void instalarActualizacion(String version);
    }

    public static class DispositivoBase {
        protected final String nombre;

        public DispositivoBase(String nombre) {
            this.nombre = nombre;
        }
    }

    public static class AltavozInteligente extends DispositivoBase implements Conectable, Actualizable {
        private String versionFirmware = "1.0.0";

        public AltavozInteligente(String nombre) {
            super(nombre);
        }

        @Override
        public void conectar(String red) {
            System.out.printf("🔊 '%s' conectado a '%s' por el puerto %d.%n",
                    this.nombre, red, Conectable.PUERTO_DEFECTO);
        }

        @Override
        public void desconectar() {
            System.out.printf("🔌 '%s' desconectado.%n", this.nombre);
        }

        @Override
        public void instalarActualizacion(String version) {
            this.versionFirmware = version;
            System.out.printf("⬆️ '%s' actualizado a firmware v%s.%n", this.nombre, this.versionFirmware);
        }
    }

    public static void main(String[] args) {
        AltavozInteligente altavoz = new AltavozInteligente("Echo Salón");

        // Polimorfismo a través de cada interfaz
        Conectable c = altavoz;
        c.conectar("WiFi-Casa");

        Actualizable a = altavoz;
        a.instalarActualizacion("2.4.1");

        c.desconectar();
        System.out.println("Puerto estándar: " + Conectable.PUERTO_DEFECTO);
    }
}
```

---

:::note[Volver a los enunciados]
Puedes repasar los enunciados propuestos sin soluciones en el [Boletín 5.1: Ejercicios Iniciales](/ProgramacionDAM/ud05/boletin-05-inicial/).
:::
