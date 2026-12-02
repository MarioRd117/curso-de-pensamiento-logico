const input = prompt("Ingrese palabra o frase");
const textoLimpio = input.replaceAll(" ", "").toLowerCase();
const textoInvertido = textoLimpio.split("").reverse().join("");

if (textoLimpio === textoInvertido) {
  console.log("Es un palíndromo");
} else {
  console.log("No es un palíndromo");
}
