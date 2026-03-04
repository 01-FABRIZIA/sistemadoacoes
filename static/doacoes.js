document.addEventListener("DOMContentLoaded", function () {

    carregarItens();
    carregarUsuarios();

    const form = document.getElementById("formDoacao");

    form.addEventListener("submit", function (e) {
        e.preventDefault();

        const item_id = parseInt(document.getElementById("item_id").value);
        const doador_id = parseInt(document.getElementById("doador_id").value);
        const recebedor_id = parseInt(document.getElementById("recebedor_id").value);

        if (!item_id || !doador_id || !recebedor_id) {
            alert("Preencha todos os campos!");
            return;
        }

        const dados = {
            item_id,
            doador_id,
            recebedor_id
        };

        fetch("/doacoes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(dados)
        })
        .then(async response => {
            const data = await response.json();
            if (!response.ok) {
                throw new Error(data.erro || "Erro na doação");
            }
            return data;
        })
        .then(() => {
            alert("Doação realizada com sucesso!");

            form.reset();

            // Atualiza listas após doar
            carregarItens();
            carregarUsuarios();
        })
        .catch(error => {
            alert("Erro: " + error.message);
        });

    });

});


/* ============================
   CARREGAR ITENS DISPONÍVEIS
============================ */
function carregarItens() {
    fetch("/itens/disponiveis")
        .then(res => res.json())
        .then(data => {
            const select = document.getElementById("item_id");

            select.innerHTML = '<option value="">Selecione o item</option>';

            data.forEach(item => {
                select.innerHTML += `
                    <option value="${item.id}">
                        ${item.nome}
                    </option>
                `;
            });
        });
}


/* ============================
   CARREGAR USUÁRIOS
============================ */
function carregarUsuarios() {

    // 🔹 DOADORES
    fetch("/usuarios")
        .then(res => res.json())
        .then(data => {

            const doadorSelect = document.getElementById("doador_id");
            doadorSelect.innerHTML = '<option value="">Selecione o doador</option>';

            data.forEach(usuario => {
                if (usuario.tipo === "doador") {
                    doadorSelect.innerHTML += `
                        <option value="${usuario.id}">
                            ${usuario.nome}
                        </option>
                    `;
                }
            });

        });


    // 🔹 RECEBEDORES
    fetch("/usuarios/recebedores")
        .then(res => res.json())
        .then(data => {

            const recebedorSelect = document.getElementById("recebedor_id");
            recebedorSelect.innerHTML = '<option value="">Selecione o recebedor</option>';

            data.forEach(usuario => {
                recebedorSelect.innerHTML += `
                    <option value="${usuario.id}">
                        ${usuario.nome}
                    </option>
                `;
            });

        });

}