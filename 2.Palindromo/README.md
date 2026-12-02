# 2. Detector de palíndromos

Este es el segundo proyecto de mi curso de Pensamiento Lógico. Pide una palabra o frase y comprueba si se lee igual de izquierda a derecha que de derecha a izquierda. Para compararla, quita los espacios y convierte el texto a minúsculas.

## Cómo ejecutarlo

Abre `palindromo.html` en un navegador. Escribe una palabra o frase en el cuadro que aparece. El resultado se muestra en la consola del navegador: abre las herramientas de desarrollador (F12) y selecciona **Consola**.

## Lo que aprendí

- Un archivo `.js` puede ejecutarse en distintos entornos. En el navegador, `prompt()` está disponible; en Node.js no existe por defecto, así que este código no se ejecuta allí sin adaptar la forma de pedir la entrada.
- `console.log()` muestra el resultado en la consola del navegador, no en el contenido visible de la página. Para mostrarlo en la página, el JavaScript debe actualizar un elemento del HTML, por ejemplo, mediante el DOM.
