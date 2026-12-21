# Painel do Julgamento Efetivo

Página independente: funciona em qualquer endereço, basta copiar esta pasta inteira.

## Como atualizar os números

Edite só o arquivo `dados.json`:

- `atualizado_em`: data da atualização, no formato 31/12/2026.
- `fase`: frase curta sobre o momento do projeto.
- `andamento`: `julgados`, `em_exame` e `devolvidos`, em números. Enquanto `julgados` for `null`, o painel mostra "Aguardando o primeiro registro". O total a examinar é calculado.
- `observacao`: frase que acompanha o andamento.

## O que não entra no painel

Número de processo, nome de parte, divisão por vara, magistrado ou servidor, dado pessoal e valor de diárias.
