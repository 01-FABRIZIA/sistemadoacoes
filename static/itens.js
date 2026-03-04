document.addEventListener("DOMContentLoaded", function () {

    carregarItens();
    carregarUsuarios();

    const form = document.getElementById("formItem");

    form.addEventListener("submit", function (e) {
        e.preventDefault();

        const quantidade = parseInt(document.getElementById("quantidade").value);
        const doadorId = parseInt(document.getElementById("usuario_id").value);

        if (quantidade <= 0) {
            alert("A quantidade deve ser maior que zero.");
            return;
        }

        const novoItem = {
            nome: document.getElementById("nome").value,
            descricao: document.getElementById("descricao").value,
            categoria: document.getElementById("categoria").value,
            quantidade: quantidade,
            doador_id: doadorId
        };

        fetch("/itens", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(novoItem)
        })
        .then(response => {
            if (!response.ok) {
                throw new Error("Erro ao cadastrar item");
            }
            return response.json();
        })
        .then(() => {
            alert("Item cadastrado com sucesso!");
            form.reset();
            carregarItens();
        })
        .catch(error => {
            console.error("Erro:", error);
            alert("Erro ao cadastrar item.");
        });
    });

});


function carregarItens() {
    fetch("/itens/disponiveis")
        .then(response => response.json())
        .then(data => {
            const tabela = document.getElementById("tabelaItens");
            tabela.innerHTML = "";

            data.forEach(item => {
                tabela.innerHTML += `
                    <tr>
                        <td>${item.id}</td>
                        <td>${item.nome}</td>
                        <td>${item.descricao}</td>
                        <td>${item.categoria}</td>
                        <td>${item.quantidade}</td>
                        <td>${item.doador_id}</td>
                        <td>
                            <a href="/doacoes_page?item_id=${item.id}" 
                               class="btn btn-sm btn-success">
                                Doar
                            </a>
                        </td>
                    </tr>
                `;
            });
        })
        .catch(error => console.error("Erro ao carregar itens:", error));
}


function carregarUsuarios() {
    fetch("/usuarios")
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById("usuario_id");

            select.innerHTML = '<option value="">Selecione o doador</option>';

            data.forEach(usuario => {
                select.innerHTML += `
                    <option value="${usuario.id}">
                        ${usuario.nome}
                    </option>
                `;
            });
        })
        .catch(error => console.error("Erro ao carregar usuários:", error));
}

