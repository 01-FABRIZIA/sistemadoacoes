document.addEventListener("DOMContentLoaded", function () {

    carregarUsuarios();

    const form = document.getElementById("formUsuario");

    form.addEventListener("submit", function (e) {
        e.preventDefault();

        const dados = {
            nome: document.getElementById("nome").value,
            email: document.getElementById("email").value,
            telefone: document.getElementById("telefone").value,
            endereco: document.getElementById("endereco").value,
            tipo: document.getElementById("tipo").value
        };

        fetch("/usuarios", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(dados)
        })
        .then(async response => {
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.erro || "Erro ao cadastrar usuário");
            }

            return data;
        })
        .then(() => {
            alert("Usuário cadastrado com sucesso!");
            form.reset();
            carregarUsuarios();
        })
        .catch(error => {
            alert("Erro: " + error.message);
        });
    });

});


function carregarUsuarios() {

    fetch("/usuarios")
        .then(res => res.json())
        .then(data => {

            const tabela = document.getElementById("tabelaUsuarios");
            tabela.innerHTML = "";

            data.forEach(usuario => {

                tabela.innerHTML += `
                    <tr>
                        <td>${usuario.id}</td>
                        <td>${usuario.nome}</td>
                        <td>${usuario.email}</td>
                        <td>${usuario.telefone}</td>
                        <td>${usuario.tipo}</td>
                    </tr>
                `;
            });

        });
}