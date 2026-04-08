const ingredientsData = [
    { name: "Фарш минтая",      id: "pollock" },
    { name: "Фарш говяжий",     id: "beef" },
    { name: "Фарш овощной",     id: "vegetables" },
    { name: "Хлеб",             id: "bread" },
    { name: "Лук репчатый",     id: "onion" },
    { name: "Чеснок",           id: "garlic" },
    { name: "Масло растительное", id: "oil" },
    { name: "Перец",            id: "pepper" }
];
let counter = 0;

function createIngredientRow() {
    counter++;
    const row = document.createElement('div');
    row.className = 'ingredient-row';

    row.innerHTML = `
        <div class="search-wrapper">
            <div class="cool-wrapper">
                <label class="text" for="input">Продукт:</label>
                <input type="text"
                    class="dropdown-search" 
                    placeholder="Поиск.." 
                    autocomplete="off"
                    name='product_${counter}'>
                <div class="ingredients-list"></div>
            </div>
            <div class="cool-wrapper-2">
                <label class="text" for="input">г/мл:</label>
                <input type="number" 
                    class="amount-input" 
                    placeholder="0.0"
                    min="0"
                    step="0.1"
                    name='weight_${counter}'>
            </div>
            <button type="button" class="delete-btn"><strong>✕</strong></button>
        </div>
    `;

    const searchInput = row.querySelector('.dropdown-search');
    const deleteBtn = row.querySelector('.delete-btn');
    const list = row.querySelector('.ingredients-list');

    function filterIngredients() {
        const searchValue = searchInput.value.toLowerCase().trim();
        list.innerHTML = '';

        const filtered = ingredientsData.filter(item =>
            item.name.toLowerCase().includes(searchValue)
        );

        if (filtered.length === 0) {
            list.style.display = 'none';
            return;
        }

        filtered.forEach(item => {
            const div = document.createElement('div');
            div.className = 'ingredient-item';
            div.textContent = item.name;

            div.addEventListener('click', () => {
                searchInput.value = item.name;
                list.style.display = 'none';
            });

            list.appendChild(div);
        });

        list.style.display = 'grid';
    }

    searchInput.addEventListener('focus', filterIngredients);
    searchInput.addEventListener('input', filterIngredients);
    searchInput.addEventListener('blur', () => {
        setTimeout(() => list.style.display = 'none', 150);
    });

    deleteBtn.addEventListener('click', () => {
        if (document.querySelectorAll('.ingredient-row').length > 0) {
            row.remove();
            counter--
        }
    });

    return row;
}

function addIngredient() {
    const container = document.getElementById('itemsDynamic');
    const newRow = createIngredientRow();
    container.appendChild(newRow);
}

document.addEventListener('DOMContentLoaded', () => {
    const dateEl = document.getElementById('currentDate');
    if (dateEl) {
        dateEl.textContent = new Date().toLocaleDateString('ru-RU') + ", г. Владивосток";
    }
});