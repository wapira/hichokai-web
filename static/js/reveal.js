// 1. reveal クラスが付いた要素を全部取ってくる
const targets = document.querySelectorAll(".reveal");

// 2. 画面に入ったかどうかを見張る係を作る
const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        if (entry.isIntersecting) {          // 画面に入ったら
            entry.target.classList.add("is-visible");   // クラスを付ける
            observer.unobserve(entry.target);   // 1回現れたら、もう見張らない
        }
    });
});

// 3. 全部の要素を見張り始める
targets.forEach((el) => observer.observe(el));