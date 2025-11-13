
package digito_verificador;

import java.util.Scanner;

public class Digito_Verificador {

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String rut, rutInvertido = "", verificador = "";
        int[] serie = {2, 3, 4, 5, 6, 7};
        int rep = 0, resultSuma = 0;

        // Entrada del RUT
        System.out.print("Ingrese su RUT (sin dígito verificador): ");
        rut = scanner.nextLine();

        while (rut.length() != 8) {
            System.out.print("RUT inválido, inténtalo de nuevo: ");
            rut = scanner.nextLine();
        }

        // Invertir el RUT
        for (int i = rut.length() - 1; i >= 0; i--) {
            rutInvertido += rut.charAt(i);
        }

        System.out.println("RUT invertido: " + rutInvertido);

        // Multiplicación por la serie
        for (int i = 0; i < rutInvertido.length(); i++) {
            int digito = Character.getNumericValue(rutInvertido.charAt(i));
            int multiplicador = serie[rep];
            int operacion = digito * multiplicador;

            System.out.println("   " + digito + " × " + multiplicador + " = " + operacion);
            resultSuma += operacion;

            rep++;
            if (rep == serie.length) {
                rep = 0;
            }
        }

        // Cálculo del dígito verificador
        int resultResto = resultSuma % 11;
        int resultTodo = 11 - resultResto;

        System.out.println();
        System.out.println("Suma total de los resultados: " + resultSuma);
        if (resultTodo == 11) {
            verificador = "0";
        } else if (resultTodo == 10) {
            verificador = "K";
        } else {
            verificador = String.valueOf(resultTodo);
        }

        System.out.println("El Dígito Verificador es: " + verificador);
    }
}



  

