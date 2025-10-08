fun main() {
    Declaração da lista com 5 valores numéricos
    val numeros = listOf(10, 5, 8, 3, 12)

    Exibir o menor valor
    val menorValor = numeros.minOrNull()
    println("Menor valor: $menorValor")

    Ordenar a lista
    val listaOrdenada = numeros.sorted()
    println("Lista ordenada: $listaOrdenada")

    Mostrar a quantidade de elementos da lista
    val quantidade = numeros.size
    println("Quantidade de elementos: $quantidade")

    Calcular a média dos valores da lista
    val media = numeros.average()
    println("Média dos valores: $media")
}
