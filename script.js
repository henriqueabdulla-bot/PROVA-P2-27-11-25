document.addEventListener('DOMContentLoaded', function() {
    const productsContainer = document.getElementById('products-container');
    const loadingElement = document.getElementById('loading');
    const errorMessage = document.getElementById('error-message');
    const emptyMessage = document.getElementById('empty-message');
    const demoMessage = document.getElementById('demo-message');
    const btnRefresh = document.getElementById('btn-refresh');

    const demoProdutos = [
        {
            id: 'demo1',
            titulo: 'Maçã Gala Orgânica',
            preco: 8.99,
            categoria: 'Fruta',
            descricao: 'Maçãs frescas cultivadas sem agrotóxicos, direto do produtor local.'
        },
        {
            id: 'demo2',
            titulo: 'Cenoura Orgânica',
            preco: 5.50,
            categoria: 'Legume',
            descricao: 'Cenouras crocantes e doces, ricas em vitamina A e betacaroteno.'
        }
    ];

    function formatPrice(price) {
        return new Intl.NumberFormat('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        }).format(price);
    }

    function getCategoryColor(categoria) {
        const colors = {
            'Fruta': 'linear-gradient(135deg, #ff8a65 0%, #ff7043 100%)',
            'Legume': 'linear-gradient(135deg, #81c784 0%, #66bb6a 100%)',
            'Verdura': 'linear-gradient(135deg, #4db6ac 0%, #26a69a 100%)'
        };
        return colors[categoria] || 'linear-gradient(135deg, #90a4ae 0%, #78909c 100%)';
    }

    function getCategoryIcon(categoria) {
        const icons = {
            'Fruta': '🍎',
            'Legume': '🥕',
            'Verdura': '🥬'
        };
        return icons[categoria] || '🌱';
    }

    function createProductCard(produto, isDemo = false) {
        const card = document.createElement('div');
        card.className = 'product-card' + (isDemo ? ' demo-card' : '');
        
        card.innerHTML = `
            <div class="product-card-header" style="background: ${getCategoryColor(produto.categoria)}">
                <div class="category-icon">${getCategoryIcon(produto.categoria)}</div>
                <h3>${escapeHtml(produto.titulo)}</h3>
                <span class="category-badge">${escapeHtml(produto.categoria)}</span>
            </div>
            <div class="product-card-body">
                <p class="product-price">${formatPrice(produto.preco)}</p>
                <p class="product-description">${escapeHtml(produto.descricao || 'Sem descrição disponível.')}</p>
            </div>
        `;
        
        return card;
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    function showLoading() {
        loadingElement.style.display = 'block';
        productsContainer.style.display = 'none';
        errorMessage.style.display = 'none';
        emptyMessage.style.display = 'none';
        if (demoMessage) demoMessage.style.display = 'none';
    }

    function showError(message) {
        loadingElement.style.display = 'none';
        productsContainer.style.display = 'none';
        errorMessage.style.display = 'block';
        emptyMessage.style.display = 'none';
        if (demoMessage) demoMessage.style.display = 'none';
        errorMessage.textContent = message;
    }

    function showEmpty() {
        loadingElement.style.display = 'none';
        productsContainer.style.display = 'none';
        errorMessage.style.display = 'none';
        emptyMessage.style.display = 'block';
        if (demoMessage) demoMessage.style.display = 'none';
    }

    function showProducts() {
        loadingElement.style.display = 'none';
        productsContainer.style.display = 'grid';
        errorMessage.style.display = 'none';
        emptyMessage.style.display = 'none';
    }

    function showDemoProducts() {
        loadingElement.style.display = 'none';
        errorMessage.style.display = 'none';
        emptyMessage.style.display = 'none';
        if (demoMessage) demoMessage.style.display = 'block';
        
        productsContainer.innerHTML = '';
        demoProdutos.forEach(produto => {
            const card = createProductCard(produto, true);
            productsContainer.appendChild(card);
        });
        productsContainer.style.display = 'grid';
    }

    async function loadProducts() {
        showLoading();
        
        try {
            const response = await fetch('/produtos');
            const data = await response.json();
            
            if (!response.ok) {
                if (data.erro && data.erro.includes('Configuração do Airtable')) {
                    showDemoProducts();
                    return;
                }
                throw new Error(data.erro || 'Erro ao carregar produtos');
            }
            
            productsContainer.innerHTML = '';
            
            if (data.length === 0) {
                showEmpty();
                return;
            }
            
            if (demoMessage) demoMessage.style.display = 'none';
            
            data.forEach(produto => {
                const card = createProductCard(produto);
                productsContainer.appendChild(card);
            });
            
            showProducts();
            
        } catch (error) {
            console.error('Erro ao carregar produtos:', error);
            showDemoProducts();
        }
    }

    btnRefresh.addEventListener('click', loadProducts);

    // Formulário de criação de produto
    const productForm = document.getElementById('product-form');
    const formMessage = document.getElementById('form-message');
    
    if (productForm) {
        productForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = {
                titulo: document.getElementById('titulo').value,
                preco: parseFloat(document.getElementById('preco').value),
                categoria: document.getElementById('categoria').value,
                descricao: document.getElementById('descricao').value
            };
            
            try {
                const response = await fetch('/produtos', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(formData)
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    formMessage.textContent = '✅ ' + data.mensagem;
                    formMessage.className = 'form-message success';
                    formMessage.style.display = 'block';
                    productForm.reset();
                    setTimeout(() => {
                        loadProducts();
                    }, 1000);
                } else {
                    const erros = data.erros ? data.erros.join(', ') : data.erro;
                    formMessage.textContent = '❌ ' + erros;
                    formMessage.className = 'form-message error';
                    formMessage.style.display = 'block';
                }
                
                setTimeout(() => {
                    formMessage.style.display = 'none';
                }, 5000);
                
            } catch (error) {
                formMessage.textContent = '❌ Erro ao criar produto: ' + error.message;
                formMessage.className = 'form-message error';
                formMessage.style.display = 'block';
            }
        });
    }

    loadProducts();
});
