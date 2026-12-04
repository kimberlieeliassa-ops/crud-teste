// Endereço da API Python (Flask)
const API_URL = "http://localhost:5000/itens"

// Executa ao carregar a página: lista os itens e configura o formulário
document.addEventListener("DOMContentLoaded", () =>{
    carregarItens();
    document.getElementById("form-cadastro").addEventListener("submit", cadastrarItem)
});

// ========================================================
// [R] READ - Lista todos os itens com requisição GET
// ========================================================
async function carregarItens() {
    try {
        const resposta = await fetch(API_URL); // GET é o método padrão do fetch
        const itens = await resposta.json();
        
        const tabela = document.getElementById("tabela-itens");
        tabela.innerHTML = ""; // Limpa a tabela antes de atualizar

        itens.forEach(item => {
            const tr = document.createElement("tr");

            const status = String(item.status || "").trim().toLowerCase();

            const botaoAcao = status === "disponivel"
            ? `<button onclick="devolverItem(${item.id})">Devolver</button>`
            : `<span>Retirado por: <b>${item.retirado_por || "Não informado"}</b></span>`;

            tr.innerHTML = `
                <td>${item.id}</td>
                <td>${item.titulo}</td>
                <td>${item.descricao || "-"}</td>
                <td>${item.local_encontrado}</td>
                <td>${item.data_encontro}</td>
                <td>${item.status}</td>
                <td>
                    ${botaoAcao}
                    <button onclick="deletaritem(${item.id})"
                    style="background: #b91c1c">excluir</button>
                </td>
            `;
            tabela.appendChild(tr);
        });
    } catch (erro) {
        console.error("Erro ao conectar com a API Python: ", erro)
    }
}

// ============================================================
// [C] CREATE - Cadastra um item com requisição POST
// ============================================================
async function cadastrarItem(evento) {
    evento.preventDefault(); // Impede o recarregamento da página

    const novoItem = {
        titulo: document.getElementById("titulo").value,
        descricao: document.getElementById("descricao").value,
        local_encontrado: document.getElementById("local_encontrado").value,
        data_encontro: document.getElementById("data_encontro").value
    };

    const resposta = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(novoItem) // Converte o objeto em JSON
    });

    if (resposta.ok) {
        document.getElementById("form-cadastro").reset();
        carregarItens(); // Atualiza a lista na tela
    } else {
        const erro = await resposta.json();
        alert ("Erro ao cadastrar: " + erro.erro);
    }
}

// ========================================================
// [U] UPDATE - Registra a devolução com requisição PUT
// ========================================================
async function devolverItem(id) {
    const nomePessoa = prompt("Digite o nome de quem está retirando o item")
    if (!nomePessoa) return;

    const resposta = await fetch(`${API_URL}/${id}/devolver`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ retirado_por: nomePessoa})
    });

    if (resposta.ok) {
        carregarItens();
    } else {
        alert("Erro ao registrar devolução.");
    }
}

// ==========================================================
// [D] DELETE - Exclui um registro com requisição DELETE
// ==========================================================

async function deletaritem(id) {
    if (!confirm("Tem certeza que deseja excluir este registro?")) return;
 
    const resposta = await fetch (`${API_URL}/${id}`, {
        method: "DELETE"
    });

    if (resposta.ok) {
        carregarItens();
    } else {
        alert("Erro ao exluir o item.")
    }
}