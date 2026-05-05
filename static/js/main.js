// Ждём загрузки страницы
document.addEventListener("DOMContentLoaded", function () {

    // Находим все кнопки фильтров и карточки
    const filterButtons = document.querySelectorAll(".filter-btn");
    const cards = document.querySelectorAll(".card");
    const noResults = document.getElementById("noResults");

    // Обработка клика по кнопке фильтра
    filterButtons.forEach(function (button) {
        button.addEventListener("click", function () {

            // Убираем активный класс у всех кнопок
            filterButtons.forEach(function (btn) {
                btn.classList.remove("active");
            });

            // Ставим активный класс на нажатую кнопку
            this.classList.add("active");

            // Получаем значение фильтра
            const filterValue = this.getAttribute("data-filter");
            let visibleCount = 0;

            // Проходим по всем карточкам
            cards.forEach(function (card) {
                const tags = card.getAttribute("data-tags");

                if (filterValue === "all") {
                    // Показать все карточки
                    card.classList.remove("hidden");
                    visibleCount++;
                } else if (tags.includes(filterValue)) {
                    // Показать, если тег совпадает
                    card.classList.remove("hidden");
                    visibleCount++;
                } else {
                    // Скрыть карточку
                    card.classList.add("hidden");
                }
            });

            // Показываем сообщение, если карточек не найдено
            if (visibleCount === 0) {
                noResults.style.display = "block";
            } else {
                noResults.style.display = "none";
            }
        });
    });
});
