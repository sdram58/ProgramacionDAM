---
title: "Solucionario 5.2: Ejercicios Intermedios Resueltos"
description: "Soluciones completas y comentadas de los 13 ejercicios intermedios de la Unidad 5 (POO Avanzada) en Java 25 LTS."
---

A continuación se presentan las soluciones íntegras, comentadas y ejecutables de los **13 ejercicios** del [Boletín 5.2 Intermedio](/ProgramacionDAM/ud05/boletin-05-intermedio/).

---

### Ejercicio 1: Agregación vs. Composición en Geometría (`Punto` y `Poligono`)

```java
import java.util.Arrays;

public class Ej01PoligonoAgregacionComposicion {

    public static class Punto {
        private double x;
        private double y;

        public Punto(double x, double y) {
            this.x = x;
            this.y = y;
        }

        // Constructor de copia
        public Punto(Punto original) {
            this.x = original.x;
            this.y = original.y;
        }

        public double getX() { return this.x; }
        public double getY() { return this.y; }
        public void setX(double x) { this.x = x; }
        public void setY(double y) { this.y = y; }

        public void desplazar(double dx, double dy) {
            this.x += dx;
            this.y += dy;
        }

        public void escalar(double fx, double fy) {
            this.x *= fx;
            this.y *= fy;
        }

        public double distancia(Punto otro) {
            return Math.hypot(this.x - otro.x, this.y - otro.y);
        }

        @Override
        public String toString() {
            return String.format("(%.2f, %.2f)", this.x, this.y);
        }
    }

    public static class Poligono {
        private final Punto[] vertices;

        public Poligono(Punto[] puntos, boolean composicionFuerte) {
            if (puntos == null || puntos.length < 3) {
                throw new IllegalArgumentException("Un polígono necesita al menos 3 vértices.");
            }
            if (composicionFuerte) {
                // COMPOSICIÓN FUERTE: Copia profunda del array y de cada Punto
                this.vertices = new Punto[puntos.length];
                for (int i = 0; i < puntos.length; i++) {
                    this.vertices[i] = new Punto(puntos[i]);
                }
            } else {
                // AGREGACIÓN DÉBIL: Comparte las referencias externas
                this.vertices = puntos;
            }
        }

        public int numVertices() {
            return this.vertices.length;
        }

        public void trasladar(double dx, double dy) {
            for (Punto p : this.vertices) {
                p.desplazar(dx, dy);
            }
        }

        public void escalar(double fx, double fy) {
            for (Punto p : this.vertices) {
                p.escalar(fx, fy);
            }
        }

        public double perimetro() {
            double suma = 0.0;
            for (int i = 0; i < this.vertices.length; i++) {
                Punto actual = this.vertices[i];
                Punto siguiente = this.vertices[(i + 1) % this.vertices.length];
                suma += actual.distancia(siguiente);
            }
            return suma;
        }

        @Override
        public String toString() {
            return String.format("Polígono[%d vértices=%s | Perímetro=%.2f]",
                    numVertices(), Arrays.toString(this.vertices), perimetro());
        }
    }

    public static void main(String[] args) {
        Punto[] trianguloBase = {
            new Punto(0, 0),
            new Punto(3, 0),
            new Punto(0, 4)
        };

        Poligono polAgregado  = new Poligono(trianguloBase, false);
        Poligono polCompuesto = new Poligono(trianguloBase, true);

        System.out.println("Antes de alterar punto externo:");
        System.out.println("  Agregado:  " + polAgregado);
        System.out.println("  Compuesto: " + polCompuesto);

        // Alteramos el primer punto desde el exterior:
        trianguloBase[0].setX(100.0);

        System.out.println("\nTras modificar trianguloBase[0].setX(100):");
        System.out.println("  Agregado (afectado): " + polAgregado);
        System.out.println("  Compuesto (inmune):  " + polCompuesto);
    }
}
```

---

### Ejercicio 2: Jerarquía Abstracta de `Vehiculo`, `Velero`, `Bicicleta` y `CocheAsegurado`

```java
public class Ej02VehiculosAsegurables {

    public interface Asegurable {
        void setCobertura();
        double getCobertura();
    }

    public static abstract class Vehiculo {
        protected String potencia;
        protected int ruedas;
        protected double precio;

        public Vehiculo(String potencia, int ruedas, double precio) {
            this.potencia = potencia;
            this.ruedas = Math.max(0, ruedas);
            setPrecio(precio);
        }

        public String getPotencia() { return this.potencia; }
        public int getRuedas() { return this.ruedas; }
        public double getPrecio() { return this.precio; }

        public abstract void setPrecio(double precio);

        @Override
        public String toString() {
            return String.format("potencia='%s', ruedas=%d, precio=%.2f€",
                    this.potencia, this.ruedas, this.precio);
        }
    }

    public static class Velero extends Vehiculo {
        private static final double PRECIO_MAX = 100_000.00;
        private int eslora;

        public Velero(int eslora, double precio) {
            super("Viento (Vela)", 0, precio);
            this.eslora = eslora;
        }

        @Override
        public void setPrecio(double precio) {
            this.precio = Math.min(Math.max(0.0, precio), PRECIO_MAX);
        }

        @Override
        public String toString() {
            return "Velero[" + super.toString() + ", eslora=" + this.eslora + "m]";
        }
    }

    public static class Bicicleta extends Vehiculo {
        private static final double PRECIO_MAX = 3_999.99;

        public Bicicleta() {
            this("Una persona", 450.00);
        }

        public Bicicleta(String potencia, double precio) {
            super(potencia, 2, precio);
        }

        @Override
        public void setPrecio(double precio) {
            this.precio = Math.min(Math.max(0.0, precio), PRECIO_MAX);
        }

        @Override
        public String toString() {
            return "Bicicleta[" + super.toString() + "]";
        }
    }

    public static class CocheAsegurado extends Vehiculo implements Asegurable {
        private static final double PRECIO_MAX = 60_000.00;
        private double cobertura;

        public CocheAsegurado(String potencia, double precio) {
            super(potencia, 4, precio);
            setCobertura();
        }

        @Override
        public void setPrecio(double precio) {
            this.precio = Math.min(Math.max(0.0, precio), PRECIO_MAX);
        }

        @Override
        public void setCobertura() {
            this.cobertura = this.precio * 0.90;
        }

        @Override
        public double getCobertura() {
            return this.cobertura;
        }

        @Override
        public String toString() {
            return String.format("CocheAsegurado[%s, cobertura=%.2f€]",
                    super.toString(), this.cobertura);
        }
    }

    public static void main(String[] args) {
        Vehiculo[] flota = {
            new Velero(12, 85_000.0),
            new Bicicleta(),
            new Bicicleta("Motor eléctrico", 5_000.0), // Se topará en 3999.99€
            new CocheAsegurado("Motor Híbrido 140CV", 28_000.0),
            new Velero(18, 120_000.0)                  // Se topará en 100000.00€
        };

        StringBuilder sb = new StringBuilder("=== INVENTARIO DE FLOTA ===\n");
        int numVeleros = 0, numBicis = 0, numCoches = 0;

        for (int i = 0; i < flota.length; i++) {
            Vehiculo v = flota[i];
            sb.append(String.format("#%d [%s] -> %s%n",
                    i + 1, v.getClass().getSimpleName(), v));

            if (v instanceof Velero) numVeleros++;
            else if (v instanceof Bicicleta) numBicis++;
            else if (v instanceof CocheAsegurado) numCoches++;
        }

        System.out.print(sb);
        System.out.printf("Resumen instanceof -> Veleros: %d | Bicicletas: %d | Coches Asegurados: %d%n",
                numVeleros, numBicis, numCoches);
    }
}
```

---

### Ejercicio 3: Polimorfismo con Interfaces en la Selección de Fútbol (`Seleccionable`)

```java
public class Ej03TestSeleccion {

    public interface Seleccionable {
        void concentrarse();
        void viajar();
        void entrenar();
        void jugarPartido();
    }

    public static abstract class MiembroSeleccionFutbol implements Seleccionable {
        protected String nombre;
        protected int edad;

        public MiembroSeleccionFutbol(String nombre, int edad) {
            this.nombre = nombre;
            this.edad = edad;
        }

        @Override
        public void concentrarse() {
            System.out.println(this.nombre + " -> concentrarse() [MiembroSeleccionFutbol]");
        }

        @Override
        public void viajar() {
            System.out.println(this.nombre + " -> viajar() [MiembroSeleccionFutbol]");
        }
    }

    public static class Futbolista extends MiembroSeleccionFutbol {
        private int dorsal;
        private String demarcacion;

        public Futbolista(String nombre, int edad, int dorsal, String demarcacion) {
            super(nombre, edad);
            this.dorsal = dorsal;
            this.demarcacion = demarcacion;
        }

        @Override
        public void entrenar() {
            System.out.println(this.nombre + " (#" + this.dorsal + ") -> entrenar() [Futbolista]");
        }

        @Override
        public void jugarPartido() {
            System.out.println(this.nombre + " (" + this.demarcacion + ") -> jugarPartido() [Futbolista]");
        }

        public void entrevista() {
            System.out.println(this.nombre + " -> entrevista() [Futbolista en zona mixta]");
        }
    }

    public static class Entrenador extends MiembroSeleccionFutbol {
        private String federacion;

        public Entrenador(String nombre, int edad, String federacion) {
            super(nombre, edad);
            this.federacion = federacion;
        }

        @Override
        public void entrenar() {
            System.out.println(this.nombre + " -> Realiza entrenar() [Entrenador]");
        }

        @Override
        public void jugarPartido() {
            System.out.println(this.nombre + " -> Realiza jugarPartido() [Entrenador]");
        }

        public void planificarEntrenamiento() {
            System.out.println(this.nombre + " (" + this.federacion + ") -> Realiza planificarEntrenamiento() [Entrenador]");
        }
    }

    public static void main(String[] args) {
        Seleccionable[] convocados = {
            new Entrenador("Luis de la Fuente", 63, "RFEF"),
            new Futbolista("Unai Simón", 27, 23, "Portero"),
            new Futbolista("Dani Carvajal", 32, 2, "Lateral Derecho")
        };

        System.out.println("--- 1. CONCENTRACIÓN ---");
        for (Seleccionable s : convocados) s.concentrarse();

        System.out.println("\n--- 2. VIAJE ---");
        for (Seleccionable s : convocados) s.viajar();

        System.out.println("\n--- 3. ENTRENAMIENTO ---");
        for (Seleccionable s : convocados) s.entrenar();

        System.out.println("\n--- 4. PARTIDO ---");
        for (Seleccionable s : convocados) s.jugarPartido();

        System.out.println("\n--- 5. ACCIONES ESPECÍFICAS (DOWNCASTING SEGURO) ---");
        for (Seleccionable s : convocados) {
            if (s instanceof Futbolista f) {
                f.entrevista();
            } else if (s instanceof Entrenador e) {
                e.planificarEntrenamiento();
            }
        }
    }
}
```

---

### Ejercicio 4: Implementación Jerárquica de la Interfaz `Imprimible`

```java
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.Arrays;

public class Ej04PersonaImprimible {

    public interface Imprimible {
        String[] contenidoCampos();

        // Método default que formatea automáticamente cualquier Imprimible
        default String contenidoString() {
            return "{" + String.join(", ", contenidoCampos()) + "}";
        }
    }

    public static abstract class Persona implements Imprimible {
        protected String nombre;
        protected LocalDate nace;

        public Persona(String nombre, LocalDate nace) {
            this.nombre = nombre;
            this.nace = nace;
        }

        @Override
        public String[] contenidoCampos() {
            DateTimeFormatter fmt = DateTimeFormatter.ofPattern("dd/MM/yyyy");
            return new String[] {
                "nombre=" + this.nombre,
                "nace=" + this.nace.format(fmt)
            };
        }
    }

    public static class Alumno extends Persona {
        private String grupo;
        private double notaMedia;

        public Alumno(String nombre, LocalDate nace, String grupo, double notaMedia) {
            super(nombre, nace);
            this.grupo = grupo;
            this.notaMedia = notaMedia;
        }

        @Override
        public String[] contenidoCampos() {
            String[] base = super.contenidoCampos();
            String[] ampliado = Arrays.copyOf(base, base.length + 2);
            ampliado[base.length]     = "grupo=" + this.grupo;
            ampliado[base.length + 1] = "notaMedia=" + this.notaMedia;
            return ampliado;
        }
    }

    public static class Profesor extends Persona {
        private String especialidad;
        private double salario;

        public Profesor(String nombre, LocalDate nace, String especialidad, double salario) {
            super(nombre, nace);
            this.especialidad = especialidad;
            this.salario = salario;
        }

        @Override
        public String[] contenidoCampos() {
            String[] base = super.contenidoCampos();
            String[] ampliado = Arrays.copyOf(base, base.length + 2);
            ampliado[base.length]     = "especialidad=" + this.especialidad;
            ampliado[base.length + 1] = "salario=" + this.salario;
            return ampliado;
        }
    }

    public static void main(String[] args) {
        Imprimible[] personas = {
            new Alumno("Clara Montes", LocalDate.of(2005, 3, 21), "1DAM-Semi", 9.1),
            new Profesor("Vicente Blasco", LocalDate.of(1978, 11, 2), "Sistemas", 2380.50)
        };

        for (Imprimible obj : personas) {
            System.out.println(obj.contenidoString());
        }
    }
}
```

---

### Ejercicio 5: Jerarquía `Intervalo`, `Localizable` e `IntervaloAbierto`

```java
import java.time.LocalDateTime;

public class Ej05Intervalos {

    public interface Localizable {
        boolean estaDentro(int x);
    }

    public static class Intervalo implements Localizable {
        private int menor;
        private int mayor;

        // Constructor por defecto apoyado en this(...) y un único instante LocalDateTime
        public Intervalo() {
            this(LocalDateTime.now());
        }

        private Intervalo(LocalDateTime ahora) {
            this(calcularD1(ahora), calcularD2(ahora));
        }

        private static int calcularD1(LocalDateTime ahora) {
            return ahora.getHour() + ahora.getSecond() * 10;
        }

        private static int calcularD2(LocalDateTime ahora) {
            int d1 = calcularD1(ahora);
            int d2 = ahora.getMonthValue() * ahora.getMinute() + 1;
            return (d1 == d2) ? d2 + 5 : d2;
        }

        public Intervalo(int menor, int mayor) {
            if (menor == mayor) {
                throw new IllegalArgumentException("Los extremos del intervalo no pueden ser iguales.");
            }
            if (mayor < menor) {
                int tmp = mayor;
                mayor = menor;
                menor = tmp;
            }
            this.menor = menor;
            this.mayor = mayor;
        }

        public int getMenor() { return this.menor; }
        public int getMayor() { return this.mayor; }

        public void setMenor(int nuevoMenor) {
            if (nuevoMenor == this.mayor) {
                throw new IllegalArgumentException("El extremo menor no puede coincidir con el mayor.");
            }
            if (nuevoMenor > this.mayor) {
                this.menor = this.mayor;
                this.mayor = nuevoMenor;
            } else {
                this.menor = nuevoMenor;
            }
        }

        public void setMayor(int nuevoMayor) {
            if (nuevoMayor == this.menor) {
                throw new IllegalArgumentException("El extremo mayor no puede coincidir con el menor.");
            }
            if (nuevoMayor < this.menor) {
                this.mayor = this.menor;
                this.menor = nuevoMayor;
            } else {
                this.mayor = nuevoMayor;
            }
        }

        @Override
        public boolean estaDentro(int x) {
            return x >= this.menor && x <= this.mayor;
        }

        @Override
        public String toString() {
            return "[" + this.menor + ", " + this.mayor + "]";
        }
    }

    public static class IntervaloAbierto extends Intervalo {
        private boolean abiertoAbajo;
        private boolean abiertoArriba;

        public IntervaloAbierto() {
            super();
            this.abiertoAbajo = true;
            this.abiertoArriba = true;
        }

        public IntervaloAbierto(int menor, int mayor, boolean abiertoAbajo, boolean abiertoArriba) {
            super(menor, mayor);
            this.abiertoAbajo = abiertoAbajo;
            this.abiertoArriba = abiertoArriba;
        }

        @Override
        public boolean estaDentro(int x) {
            if (!super.estaDentro(x)) {
                return false;
            }
            if (this.abiertoAbajo && x <= getMenor()) {
                return false;
            }
            if (this.abiertoArriba && x >= getMayor()) {
                return false;
            }
            return true;
        }

        @Override
        public String toString() {
            char izq = this.abiertoAbajo ? '(' : '[';
            char der = this.abiertoArriba ? ')' : ']';
            return izq + "" + getMenor() + ", " + getMayor() + der;
        }
    }

    public static void main(String[] args) {
        Intervalo cerrado = new Intervalo(10, 2); // Se ordena a [2, 10]
        IntervaloAbierto abierto = new IntervaloAbierto(2, 10, true, false); // (2, 10]

        System.out.println("Intervalo cerrado " + cerrado + " -> ¿Contiene el 2? " + cerrado.estaDentro(2));
        System.out.println("Intervalo semiabierto " + abierto + " -> ¿Contiene el 2? " + abierto.estaDentro(2));
        System.out.println("Intervalo semiabierto " + abierto + " -> ¿Contiene el 10? " + abierto.estaDentro(10));
    }
}
```

---

### Ejercicio 6: Clases Anidadas Estáticas de Doble Precisión (`Punto2D.Float` y `Punto2D.Double`)

```java
public abstract class Punto2D {

    public abstract double getX();
    public abstract double getY();
    public abstract Punto2D suma(Punto2D otro);

    // 1. Clase estática anidada para ahorrar RAM (coordenadas float)
    public static class Float extends Punto2D {
        private float x;
        private float y;

        public Float() { this(0.0f, 0.0f); }
        public Float(float x, float y) {
            this.x = x;
            this.y = y;
        }

        @Override public double getX() { return this.x; }
        @Override public double getY() { return this.y; }

        @Override
        public Punto2D suma(Punto2D otro) {
            return new Punto2D.Float(
                    (float) (this.x + otro.getX()),
                    (float) (this.y + otro.getY())
            );
        }

        @Override
        public String toString() {
            return "(" + this.x + "f, " + this.y + "f)";
        }
    }

    // 2. Clase estática anidada para máxima precisión (coordenadas double)
    public static class Double extends Punto2D {
        private double x;
        private double y;

        public Double() { this(0.0, 0.0); }
        public Double(double x, double y) {
            this.x = x;
            this.y = y;
        }

        @Override public double getX() { return this.x; }
        @Override public double getY() { return this.y; }

        @Override
        public Punto2D suma(Punto2D otro) {
            return new Punto2D.Double(
                    this.x + otro.getX(),
                    this.y + otro.getY()
            );
        }

        @Override
        public String toString() {
            return "(" + this.x + ", " + this.y + ")";
        }
    }

    public static void main(String[] args) {
        System.out.println("Queremos poco gasto (RAM y CPU):");
        Punto2D p1 = new Punto2D.Float(1.0f, 2.0f);
        Punto2D p2 = new Punto2D.Float(1 / 3.0f, 2.0f);
        System.out.println("  p1 = " + p1 + " y p2 = " + p2);
        System.out.println("  p1.suma(p2) = " + p1.suma(p2));

        System.out.println("\nQueremos máxima precisión:");
        Punto2D p3 = new Punto2D.Double(1.0, 2.0);
        Punto2D p4 = new Punto2D.Double(1 / 3.0, 2.0);
        System.out.println("  p3 = " + p3 + " y p4 = " + p4);
        System.out.println("  p3.suma(p4) = " + p3.suma(p4));

        System.out.println("\nPodemos mezclar ambos tipos polimórficamente:");
        System.out.println("  p1.suma(p3) = " + p1.suma(p3));
        System.out.println("  p3.suma(p1) = " + p3.suma(p1));
    }
}
```

---

### Ejercicio 7: Clases Internas de Instancia (`Libro.Capitulo`) y Clases Locales

```java
public class Ej07ClasesInternasLibro {

    public static class Libro {
        private final String titulo;
        private final Capitulo[] capitulos;
        private int numCapitulos;

        public Libro(String titulo, int maxCapitulos) {
            this.titulo = titulo;
            this.capitulos = new Capitulo[Math.max(1, maxCapitulos)];
            this.numCapitulos = 0;
        }

        // Clase interna no estática: ligada a una instancia concreta de Libro
        public class Capitulo {
            private final String nombre;
            private final int paginas;

            public Capitulo(String nombre, int paginas) {
                this.nombre = nombre;
                this.paginas = paginas;
            }

            @Override
            public String toString() {
                // Accede directamente al atributo privado 'titulo' del Libro contenedor
                return String.format("[%s] %s (%d págs.)", titulo, this.nombre, this.paginas);
            }
        }

        public boolean anadirCapitulo(String nombre, int paginas) {
            if (this.numCapitulos >= this.capitulos.length) return false;
            this.capitulos[this.numCapitulos++] = this.new Capitulo(nombre, paginas);
            return true;
        }

        public void imprimirIndice(String formato) {
            // Clase interna local dentro del método
            class FormateadorIndice {
                public void mostrar() {
                    System.out.println("=== ÍNDICE (" + formato + "): " + titulo + " ===");
                    for (int i = 0; i < numCapitulos; i++) {
                        System.out.println("  " + (i + 1) + ". " + capitulos[i]);
                    }
                }
            }
            new FormateadorIndice().mostrar();
        }
    }

    public static void main(String[] args) {
        Libro libro = new Libro("Java 25 LTS a Fondo", 10);
        libro.anadirCapitulo("Composición Segura", 32);
        libro.anadirCapitulo("Herencia y Polimorfismo", 48);

        // Instanciación externa de una clase interna de instancia con objeto.new
        Libro.Capitulo apendice = libro.new Capitulo("Apéndice UML", 16);
        System.out.println("Capítulo suelto: " + apendice);

        libro.imprimirIndice("PDF");
    }
}
```

---

### Ejercicio 8: Sistema Bancario Abstracto (`CuentaBancaria`, `CuentaCorriente` y `CuentaAhorro`)

```java
public class Ej08BancoAbstracto {

    public static abstract class CuentaBancaria {
        public static final double INTERES_ANUAL_BASICO = 0.025; // 2.5%
        protected final String iban;
        protected double saldo;

        public CuentaBancaria(String iban, double saldoInicial) {
            this.iban = iban;
            this.saldo = Math.max(0.0, saldoInicial);
        }

        public String getIban() { return this.iban; }
        public double getSaldo() { return this.saldo; }

        // Método privado general reutilizado por ingresar, retirar y traspasar
        private void anadir(double cantidad) {
            this.saldo += cantidad;
        }

        public void ingresar(double cantidad) {
            if (cantidad > 0) anadir(cantidad);
        }

        public boolean retirar(double cantidad) {
            if (cantidad > 0 && this.saldo >= cantidad) {
                anadir(-cantidad);
                return true;
            }
            return false;
        }

        public boolean traspasar(CuentaBancaria destino, double cantidad) {
            if (destino != null && this.retirar(cantidad)) {
                destino.ingresar(cantidad);
                return true;
            }
            return false;
        }

        public abstract void calcularIntereses();

        @Override
        public String toString() {
            return String.format("%s[IBAN=%s | Saldo=%.2f €]",
                    getClass().getSimpleName(), this.iban, this.saldo);
        }
    }

    public static class CuentaCorriente extends CuentaBancaria {
        public CuentaCorriente(String iban, double saldoInicial) {
            super(iban, saldoInicial);
        }

        @Override
        public void calcularIntereses() {
            double intereses = this.saldo * INTERES_ANUAL_BASICO;
            ingresar(intereses);
        }
    }

    public static class CuentaAhorro extends CuentaBancaria {
        public static final double SALDO_MINIMO = 3_000.00;

        public CuentaAhorro(String iban, double saldoInicial) {
            super(iban, saldoInicial);
        }

        @Override
        public void calcularIntereses() {
            double tasa = (this.saldo < SALDO_MINIMO)
                    ? (INTERES_ANUAL_BASICO / 2.0)
                    : (INTERES_ANUAL_BASICO * 2.0);
            ingresar(this.saldo * tasa);
        }
    }

    public static void main(String[] args) {
        CuentaCorriente cc = new CuentaCorriente("ES11-0001", 2_000.0);
        CuentaAhorro caBaja = new CuentaAhorro("ES22-0002", 1_500.0); // < 3000 -> mitad interés
        CuentaAhorro caAlta = new CuentaAhorro("ES33-0003", 5_000.0); // >= 3000 -> doble interés
        CuentaBancaria[] cuentas = { cc, caBaja, caAlta };

        cc.traspasar(caBaja, 500.0);

        System.out.println("--- ANTES DE CALCULAR INTERESES ---");
        for (CuentaBancaria c : cuentas) System.out.println("  " + c);

        for (CuentaBancaria c : cuentas) c.calcularIntereses();

        System.out.println("\n--- DESPUÉS DE CALCULAR INTERESES ANUALES ---");
        for (CuentaBancaria c : cuentas) System.out.println("  " + c);
    }
}
```

---

### Ejercicio 9: Sistema Solar Jerárquico (`Astro`, `Planeta` y `Satelite`)

```java
public class Ej09SistemaSolar {

    public static abstract class Astro {
        protected String nombre;
        protected double masa;
        protected double diametroMedio;
        protected double periodoRotacion;
        protected double periodoTraslacion;
        protected double distanciaMedia;

        public Astro(String nombre, double masa, double diametroMedio,
                     double periodoRotacion, double periodoTraslacion, double distanciaMedia) {
            this.nombre = nombre;
            this.masa = masa;
            this.diametroMedio = diametroMedio;
            this.periodoRotacion = periodoRotacion;
            this.periodoTraslacion = periodoTraslacion;
            this.distanciaMedia = distanciaMedia;
        }

        public String getNombre() { return this.nombre; }
        public abstract void muestra();
    }

    public static class Planeta extends Astro {
        private final boolean orbitaAlSol;
        private final Satelite[] satelites;
        private int numSatelites;

        public Planeta(String nombre, double masa, double diametroMedio,
                       double periodoRotacion, double periodoTraslacion,
                       double distanciaAlSol, boolean orbitaAlSol, int maxSatelites) {
            super(nombre, masa, diametroMedio, periodoRotacion, periodoTraslacion, distanciaAlSol);
            this.orbitaAlSol = orbitaAlSol;
            this.satelites = new Satelite[Math.max(1, maxSatelites)];
            this.numSatelites = 0;
        }

        public boolean anadirSatelite(Satelite s) {
            if (s == null || this.numSatelites >= this.satelites.length) {
                return false;
            }
            this.satelites[this.numSatelites++] = s;
            return true;
        }

        @Override
        public void muestra() {
            System.out.printf("🌍 PLANETA: %s | Masa: %.2e kg | Diámetro: %.0f km | Dist. al Sol: %.1f Mkm | Órbita solar: %b%n",
                    this.nombre, this.masa, this.diametroMedio, this.distanciaMedia, this.orbitaAlSol);
            if (this.numSatelites > 0) {
                System.out.println("   Satélites que lo orbitan:");
                for (int i = 0; i < this.numSatelites; i++) {
                    System.out.println("     - " + this.satelites[i].getNombre());
                }
            }
        }
    }

    public static class Satelite extends Astro {
        private final Planeta planetaQueOrbita;

        public Satelite(String nombre, double masa, double diametroMedio,
                        double periodoRotacion, double periodoTraslacion,
                        double distanciaAlPlaneta, Planeta planeta) {
            super(nombre, masa, diametroMedio, periodoRotacion, periodoTraslacion, distanciaAlPlaneta);
            this.planetaQueOrbita = planeta;
            if (planeta != null) {
                planeta.anadirSatelite(this);
            }
        }

        @Override
        public void muestra() {
            System.out.printf("🌙 SATÉLITE: %s (orbita a %s) | Diámetro: %.0f km | Dist. planetaria: %.0f km%n",
                    this.nombre, this.planetaQueOrbita.getNombre(), this.diametroMedio, this.distanciaMedia);
        }
    }

    public static void main(String[] args) {
        Planeta tierra = new Planeta("Tierra", 5.97e24, 12742, 24.0, 365.25, 149.6, true, 5);
        Satelite luna = new Satelite("Luna", 7.34e22, 3474, 655.7, 655.7, 384400, tierra);

        Planeta jupiter = new Planeta("Júpiter", 1.89e27, 139820, 9.9, 4332.6, 778.5, true, 10);
        Satelite io = new Satelite("Ío", 8.93e22, 3643, 42.5, 42.5, 421700, jupiter);
        Satelite europa = new Satelite("Europa", 4.80e22, 3121, 85.2, 85.2, 670900, jupiter);

        Astro[] catalogo = { tierra, luna, jupiter, io, europa };

        for (Astro a : catalogo) {
            a.muestra();
        }
    }
}
```

---

### Ejercicio 10: Flota Multimodal de Transporte con Validación Regex de Matrículas

```java
public class Ej10FlotaMultimodal {

    public static abstract class Vehiculo {
        protected final String matricula;
        protected final String modelo;

        public Vehiculo(String matricula, String modelo, String patronRegex) {
            if (matricula == null || !matricula.matches(patronRegex)) {
                throw new IllegalArgumentException(
                        "Matrícula inválida '" + matricula + "' para el patrón " + patronRegex);
            }
            this.matricula = matricula.toUpperCase();
            this.modelo = modelo;
        }

        public abstract void imprimir();
    }

    // 1. Rama Terrestre (4 números y 3 letras)
    public static class Terrestre extends Vehiculo {
        protected final int numRuedas;

        public Terrestre(String matricula, String modelo, int numRuedas) {
            super(matricula, modelo, "\\d{4}[A-Za-z]{3}");
            this.numRuedas = numRuedas;
        }

        @Override
        public void imprimir() {
            System.out.printf("Terrestre[mat=%s, mod=%s, ruedas=%d]%n",
                    this.matricula, this.modelo, this.numRuedas);
        }
    }

    public static class Coche extends Terrestre {
        private boolean aireAcondicionado;

        public Coche(String matricula, String modelo, boolean aireAcondicionado) {
            super(matricula, modelo, 4);
            this.aireAcondicionado = aireAcondicionado;
        }

        @Override
        public void imprimir() {
            System.out.printf("Coche[mat=%s, mod=%s, ruedas=%d, A/A=%b]%n",
                    this.matricula, this.modelo, this.numRuedas, this.aireAcondicionado);
        }
    }

    public static class Moto extends Terrestre {
        private String color;

        public Moto(String matricula, String modelo, String color) {
            super(matricula, modelo, 2);
            this.color = color;
        }

        @Override
        public void imprimir() {
            System.out.printf("Moto[mat=%s, mod=%s, ruedas=%d, color=%s]%n",
                    this.matricula, this.modelo, this.numRuedas, this.color);
        }
    }

    // 2. Rama Acuática (de 3 a 10 letras)
    public static class Acuatico extends Vehiculo {
        protected final double eslora;

        public Acuatico(String matricula, String modelo, double eslora) {
            super(matricula, modelo, "[A-Za-z]{3,10}");
            this.eslora = eslora;
        }

        @Override
        public void imprimir() {
            System.out.printf("Acuático[mat=%s, mod=%s, eslora=%.1fm]%n",
                    this.matricula, this.modelo, this.eslora);
        }
    }

    public static class Barco extends Acuatico {
        private boolean tieneMotor;

        public Barco(String matricula, String modelo, double eslora, boolean tieneMotor) {
            super(matricula, modelo, eslora);
            this.tieneMotor = tieneMotor;
        }

        @Override
        public void imprimir() {
            System.out.printf("Barco[mat=%s, mod=%s, eslora=%.1fm, motor=%b]%n",
                    this.matricula, this.modelo, this.eslora, this.tieneMotor);
        }
    }

    public static class Submarino extends Acuatico {
        private double profundidadMaxima;

        public Submarino(String matricula, String modelo, double eslora, double profundidadMaxima) {
            super(matricula, modelo, eslora);
            this.profundidadMaxima = profundidadMaxima;
        }

        @Override
        public void imprimir() {
            System.out.printf("Submarino[mat=%s, mod=%s, eslora=%.1fm, profMax=%.0fm]%n",
                    this.matricula, this.modelo, this.eslora, this.profundidadMaxima);
        }
    }

    // 3. Rama Aérea (4 letras y 6 números)
    public static class Aereo extends Vehiculo {
        protected final int numAsientos;

        public Aereo(String matricula, String modelo, int numAsientos) {
            super(matricula, modelo, "[A-Za-z]{4}\\d{6}");
            this.numAsientos = numAsientos;
        }

        @Override
        public void imprimir() {
            System.out.printf("Aéreo[mat=%s, mod=%s, asientos=%d]%n",
                    this.matricula, this.modelo, this.numAsientos);
        }
    }

    public static class Avion extends Aereo {
        private double tiempoMaximoVuelo;

        public Avion(String matricula, String modelo, int numAsientos, double tiempoMaximoVuelo) {
            super(matricula, modelo, numAsientos);
            this.tiempoMaximoVuelo = tiempoMaximoVuelo;
        }

        @Override
        public void imprimir() {
            System.out.printf("Avión[mat=%s, mod=%s, asientos=%d, autonomía=%.1fh]%n",
                    this.matricula, this.modelo, this.numAsientos, this.tiempoMaximoVuelo);
        }
    }

    public static class Helicoptero extends Aereo {
        private int numHelices;

        public Helicoptero(String matricula, String modelo, int numAsientos, int numHelices) {
            super(matricula, modelo, numAsientos);
            this.numHelices = numHelices;
        }

        @Override
        public void imprimir() {
            System.out.printf("Helicóptero[mat=%s, mod=%s, asientos=%d, hélices=%d]%n",
                    this.matricula, this.modelo, this.numAsientos, this.numHelices);
        }
    }

    public static void main(String[] args) {
        Vehiculo[] flota = {
            new Terrestre("1234BCD", "Remolque Industrial", 6),
            new Coche("5678FGH", "Seat León", true),
            new Moto("9012JKL", "Yamaha MT-07", "Azul"),
            new Acuatico("NAUTILUS", "Balsa Salvavidas", 4.5),
            new Barco("POSEIDON", "Ferry Balearia", 120.0, true),
            new Submarino("PERAL", "S-81 Isaac Peral", 80.8, 460.0),
            new Aereo("ECAA000111", "Globo Aerostático", 8),
            new Avion("IBEX123456", "Airbus A350", 348, 16.5),
            new Helicoptero("HELI654321", "Airbus H135", 7, 2)
        };

        for (Vehiculo v : flota) {
            v.imprimir();
        }
    }
}
```

---

### Ejercicio 11: Arquitectura con Clases Abstractas e Interfaces (`La Granja`)

```java
import java.time.LocalDateTime;

public class Ej11LaGranja {

    public interface Volador { void vuela(); }
    public interface Trabajador { void trabaja(); }
    public interface MascotaHabladora {
        void acompanaEnCasa();
        void habla();
    }

    public static abstract class AnimalGranja {
        protected LocalDateTime nace;

        public AnimalGranja() {
            this.nace = LocalDateTime.now();
        }

        public abstract void naceDe();
    }

    public static abstract class AnimalDomestico extends AnimalGranja { }

    public static class Vaca extends AnimalDomestico implements Trabajador {
        @Override public void naceDe() { System.out.println("La vaca nace del vientre materno (vivíparo)."); }
        @Override public void trabaja() { System.out.println("La vaca produce leche y tira del carro."); }
    }

    public static class Gallina extends AnimalDomestico implements Volador, Trabajador {
        @Override public void naceDe() { System.out.println("La gallina nace de un huevo (ovíparo)."); }
        @Override public void vuela() { System.out.println("La gallina da pequeños vuelos rasantes en el corral."); }
        @Override public void trabaja() { System.out.println("La gallina pone huevos frescos cada mañana."); }
    }

    public static class Perro extends AnimalDomestico implements Trabajador, MascotaHabladora {
        @Override public void naceDe() { System.out.println("El perro nace de parto (vivíparo)."); }
        @Override public void trabaja() { System.out.println("El perro pastorea el rebaño y vigila la granja."); }
        @Override public void acompanaEnCasa() { System.out.println("El perro duerme junto a la chimenea."); }
        @Override public void habla() { System.out.println("El perro dice: ¡Guau, guau!"); }
    }

    public static class Gato extends AnimalDomestico implements MascotaHabladora {
        @Override public void naceDe() { System.out.println("El gato nace de parto (vivíparo)."); }
        @Override public void acompanaEnCasa() { System.out.println("El gato ronronea en el sofá."); }
        @Override public void habla() { System.out.println("El gato dice: ¡Miau!"); }
    }

    public static class Tigre extends AnimalGranja { // Salvaje: NO extiende AnimalDomestico
        @Override public void naceDe() { System.out.println("El tigre nace en la selva (vivíparo)."); }
    }

    // MulaMecanica NO es un animal, pero SÍ implementa Trabajador
    public static class MulaMecanica implements Trabajador {
        @Override public void trabaja() { System.out.println("La mula mecánica ara la tierra con motor diésel."); }
    }

    public static void main(String[] args) {
        Trabajador[] fuerzaTrabajo = { new Vaca(), new Gallina(), new Perro(), new MulaMecanica() };
        System.out.println("=== JORNADA DE TRABAJO EN LA GRANJA ===");
        for (Trabajador t : fuerzaTrabajo) {
            t.trabaja();
        }
    }
}
```

---

### Ejercicio 12: Asociación Bidireccional Sincronizada (`Curso` ↔ `Estudiante`) y Jerarquía Sellada de Calificación

```java
public class Ej12BidireccionalYSellada {

    public static class Estudiante {
        private final String nombre;
        private Curso cursoActual;

        public Estudiante(String nombre) {
            this.nombre = nombre;
        }

        public String getNombre() { return this.nombre; }
        public Curso getCursoActual() { return this.cursoActual; }

        void asignarCurso(Curso curso) {
            this.cursoActual = curso;
        }
    }

    public static class Curso {
        private final String nombre;
        private final Estudiante[] inscritos;
        private int numInscritos = 0;

        public Curso(String nombre, int capacidad) {
            this.nombre = nombre;
            this.inscritos = new Estudiante[Math.max(1, capacidad)];
        }

        public String getNombre() { return this.nombre; }

        public boolean matricular(Estudiante e) {
            if (e == null || this.numInscritos >= this.inscritos.length) return false;
            if (e.getCursoActual() == this) return true;

            // Sincronización bidireccional: si tenía curso previo, se desvincula primero
            if (e.getCursoActual() != null) {
                e.getCursoActual().darDeBaja(e);
            }
            this.inscritos[this.numInscritos++] = e;
            e.asignarCurso(this);
            return true;
        }

        public boolean darDeBaja(Estudiante e) {
            for (int i = 0; i < this.numInscritos; i++) {
                if (this.inscritos[i] == e) {
                    for (int j = i; j < this.numInscritos - 1; j++) {
                        this.inscritos[j] = this.inscritos[j + 1];
                    }
                    this.inscritos[--this.numInscritos] = null;
                    e.asignarCurso(null);
                    return true;
                }
            }
            return false;
        }

        public void listar() {
            System.out.print("Curso " + this.nombre + " (" + this.numInscritos + "): ");
            for (int i = 0; i < this.numInscritos; i++) {
                System.out.print(this.inscritos[i].getNombre() + (i < this.numInscritos - 1 ? ", " : ""));
            }
            System.out.println();
        }
    }

    // Jerarquía sellada para el acta de evaluación
    public sealed interface ResultadoEvaluacion permits Aprobado, Suspenso, NoPresentado {}
    public record Aprobado(double nota) implements ResultadoEvaluacion {}
    public record Suspenso(double nota, String recuperacion) implements ResultadoEvaluacion {}
    public record NoPresentado(String motivo) implements ResultadoEvaluacion {}

    public static void main(String[] args) {
        Curso dam1 = new Curso("1º DAM", 30);
        Curso daw1 = new Curso("1º DAW", 30);

        Estudiante ana = new Estudiante("Ana");
        Estudiante luis = new Estudiante("Luis");

        dam1.matricular(ana);
        dam1.matricular(luis);
        dam1.listar();

        // Luis cambia de curso: se actualiza automáticamente en 1º DAM y en 1º DAW
        daw1.matricular(luis);
        dam1.listar();
        daw1.listar();
        System.out.println("Curso actual de Luis: " + luis.getCursoActual().getNombre());

        ResultadoEvaluacion[] actas = {
            new Aprobado(8.5),
            new Suspenso(4.2, "Junio"),
            new NoPresentado("Baja médica")
        };

        System.out.println("\n=== ACTAS FINALES ===");
        for (ResultadoEvaluacion r : actas) {
            if (r instanceof Aprobado a) {
                System.out.printf("APROBADO con %.1f%n", a.nota());
            } else if (r instanceof Suspenso s) {
                System.out.printf("SUSPENSO (%.1f) -> Convocatoria: %s%n", s.nota(), s.recuperacion());
            } else if (r instanceof NoPresentado np) {
                System.out.printf("NO PRESENTADO (%s)%n", np.motivo());
            }
        }
    }
}
```

---

### Ejercicio 13: Herencia Múltiple entre Interfaces, Colisión de Firmas e Implementación en Superclase (Apdo. 5.2)

```java
public class Ej13HerenciaInterfaces {

    public interface Leible {
        String leer();
        String getIdentificador();
    }

    public interface Escribible {
        void escribir(String contenido);
        String getIdentificador(); // Idéntica firma y retorno: sin conflicto
    }

    // Herencia múltiple entre interfaces mediante extends
    public interface ArchivoEditable extends Leible, Escribible {
        void guardar();
    }

    // La superclase implementa la interfaz; todas sus hijas la heredan automáticamente
    public static abstract class RecursoBase implements ArchivoEditable {
        protected final String ruta;
        protected String contenido = "";

        public RecursoBase(String ruta) {
            this.ruta = ruta;
        }

        @Override
        public String getIdentificador() {
            return this.ruta;
        }

        @Override
        public String leer() {
            return this.contenido;
        }
    }

    public static class DocumentoTexto extends RecursoBase {
        private boolean guardado = true;

        public DocumentoTexto(String ruta) {
            super(ruta);
        }

        @Override
        public void escribir(String contenido) {
            this.contenido = contenido;
            this.guardado = false;
        }

        @Override
        public void guardar() {
            this.guardado = true;
            System.out.println("💾 Guardado en disco: " + getIdentificador());
        }

        @Override
        public String leer() {
            // Ampliación apoyándose en super.leer()
            return "[Estado: " + (this.guardado ? "Guardado" : "Sin guardar") + "] " + super.leer();
        }
    }

    /*
     * Nota sobre colisión de nombres (Apdo. 5.2):
     * Si Leible declarara `int getIdentificador()` y Escribible declarara `String getIdentificador()`,
     * se produciría un ERROR DE COMPILACIÓN irresoluble en `ArchivoEditable` (y en cualquier clase
     * que implemente ambas), porque Java no permite sobrecargar métodos cambiando únicamente
     * el tipo de retorno.
     */
    public static void main(String[] args) {
        ArchivoEditable doc = new DocumentoTexto("/docs/apuntes_ud05.md");
        doc.escribir("Herencia múltiple de interfaces en Java 25.");
        System.out.println(doc.leer());
        doc.guardar();
        System.out.println(doc.leer());
    }
}
```

---

:::note[Volver a los enunciados]
Puedes repasar los enunciados propuestos sin soluciones en el [Boletín 5.2: Ejercicios Intermedios](/ProgramacionDAM/ud05/boletin-05-intermedio/).
:::
