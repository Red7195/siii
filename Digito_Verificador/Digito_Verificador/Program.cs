using System.ComponentModel.Design;
using System.Linq.Expressions;
using System.Net.Security;

Console.WriteLine("Ingrese su Rut:");
string Rut = Console.ReadLine();
string RutInvertido = "";
int numero = 0;
while (Rut.Length != 8)
{
    Console.Clear();
    Console.WriteLine("Rut inválido. Inténtelo de nuevo:");
    Rut = Console.ReadLine();
}

for (int i = Rut.Length - 1; i >= 0; i--)
    RutInvertido += Rut.Substring(i, 1);
Console.WriteLine("Tu Rut Invertido Es: " + RutInvertido);

int[] Serie = new int[6];

Serie[0] = 2;
Serie[1] = 3;
Serie[2] = 4;
Serie[3] = 5;
Serie[4] = 6;
Serie[5] = 7;

int Rep = 0;
int Ope = 0;
int Result_Suma = 0;
int Result_Resto = 0;
int Resultado = 0;
for (int i = 0; i < RutInvertido.Length; i++)
{
     Ope = int.Parse(RutInvertido.Substring(i, 1)) * Serie[Rep]; 
        Console.WriteLine(" " + RutInvertido.Substring(i,1) + "x" + Serie[Rep] + " = " + Ope);
        Rep++;
     Result_Suma = Result_Suma + Ope;
    if (Rep == 6)
    {
        Rep = 0;
    } 
}
Console.WriteLine("Suma De todos los resultado : " + Result_Suma);
Result_Resto = Result_Suma % 11;
Resultado = 11 - Result_Resto;

if (Resultado == 11)
{
    Console.WriteLine("El Digito Verificador es 0");
}
else if (Resultado == 10)
{
    Console.WriteLine("El Digito Verificador es K");
}
else
{
    Console.WriteLine("El Digito Verificador es : " + Resultado);
}
