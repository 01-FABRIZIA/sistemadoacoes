document.addEventListener("DOMContentLoaded", function () {
    carregarDashboard();
});

let gridColetados = null;

function carregarDashboard() {

    // TOTAL USUÁRIOS
    fetch("/usuarios")
        .then(res => res.json())
        .then(data => {
            document.getElementById("totalUsuarios").textContent = data.length;
        });

    // ITENS DISPONÍVEIS
    fetch("/itens/disponiveis")
        .then(res => res.json())
        .then(data => {
            document.getElementById("totalItens").textContent = data.length;
        });

    // COLETADOS
    fetch("/coletados")
        .then(res => res.json())
        .then(data => {

            document.getElementById("totalColetados").textContent = data.length;

            if (gridColetados) {
                gridColetados.destroy();
            }

            gridColetados = new gridjs.Grid({
                columns: [
                    { name: "ID", hidden: true }, // ID escondido da busca
                    { name: "Item" },
                    { name: "Recebedor" },
                    { name: "Data da Coleta" }
                ],

                data: data.map(c => [
                    c.id,
                    c.item_nome,
                    c.recebedor_nome,
                    new Date(c.data_coleta).toLocaleString()
                ]),

                // 🔎 busca padrão do Grid.js (funciona perfeitamente)
                search: true,

                pagination: {
                    limit: 5
                },

                sort: true
            });

            gridColetados.render(document.getElementById("gridColetados"));

        })
        .catch(error => {
            console.error("Erro ao carregar coletados:", error);
        });
}