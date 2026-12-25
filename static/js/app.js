document.addEventListener('DOMContentLoaded', () => {
  // Mobile navigation toggle
  const toggleBtn = document.querySelector('.mobile-toggle');
  const navbar = document.querySelector('.navbar');
  if (toggleBtn && navbar) {
    toggleBtn.addEventListener('click', () => {
      navbar.classList.toggle('nav-open');
    });
  }

  // Auto-dismiss flash messages
  document.querySelectorAll('.flash').forEach((el) => {
    setTimeout(() => {
      el.style.opacity = '0';
      el.style.transform = 'translateX(20px)';
      setTimeout(() => el.remove(), 300);
    }, 4500);
  });

  // Live project search & filter on catalogue page
  const searchInput = document.getElementById('filter-search');
  const categorySelect = document.getElementById('filter-category');
  const difficultySelect = document.getElementById('filter-difficulty');
  const resetBtn = document.getElementById('filter-reset');
  const projectsContainer = document.getElementById('projects-results');
  const resultCount = document.getElementById('result-count');

  if (projectsContainer && (searchInput || categorySelect || difficultySelect)) {
    const fetchProjects = async () => {
      const params = new URLSearchParams();
      if (searchInput && searchInput.value.trim()) params.set('q', searchInput.value.trim());
      if (categorySelect && categorySelect.value) params.set('category', categorySelect.value);
      if (difficultySelect && difficultySelect.value) params.set('difficulty', difficultySelect.value);

      try {
        const res = await fetch(`/api/projects?${params.toString()}`);
        if (!res.ok) throw new Error('Failed to load projects');
        const data = await res.json();
        renderProjects(data.projects || []);
      } catch (err) {
        projectsContainer.innerHTML = `<div class="empty-state">Unable to load projects right now. Please refresh the page.</div>`;
      }
    };

    const escapeHtml = (str) =>
      String(str || '').replace(/[&<>"']/g, (m) => ({
        '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
      }[m]));

    const renderProjects = (projects) => {
      if (resultCount) {
        resultCount.textContent = `Showing ${projects.length} project${projects.length === 1 ? '' : 's'}`;
      }
      if (!projects.length) {
        projectsContainer.innerHTML = `
          <div class="empty-state">
            <h3>No matching projects found</h3>
            <p>Try adjusting your search keywords, category, or difficulty level.</p>
          </div>`;
        return;
      }

      projectsContainer.innerHTML = projects.map((p) => {
        const diffClass = `badge-${escapeHtml(p.difficulty.toLowerCase())}`;
        const techs = (p.technologies || '').split(',').slice(0, 3).map((t) =>
          `<span class="tech-tag">${escapeHtml(t.trim())}</span>`
        ).join('');
        return `
          <article class="project-card">
            <div class="project-meta">
              <span class="project-id">${escapeHtml(p.project_code)}</span>
              <span class="badge ${diffClass}">${escapeHtml(p.difficulty)}</span>
            </div>
            <div class="project-category-tag">${escapeHtml(p.category_name)}</div>
            <h3><a href="/projects/${encodeURIComponent(p.id)}">${escapeHtml(p.title)}</a></h3>
            <p>${escapeHtml(p.description)}</p>
            <div class="tech-tags">${techs}</div>
            <a href="/projects/${encodeURIComponent(p.id)}" class="btn btn-secondary btn-sm">View Details &rarr;</a>
          </article>`;
      }).join('');
    };

    let debounceTimer;
    if (searchInput) {
      searchInput.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(fetchProjects, 200);
      });
    }
    if (categorySelect) categorySelect.addEventListener('change', fetchProjects);
    if (difficultySelect) difficultySelect.addEventListener('change', fetchProjects);
    if (resetBtn) {
      resetBtn.addEventListener('click', () => {
        if (searchInput) searchInput.value = '';
        if (categorySelect) categorySelect.value = '';
        if (difficultySelect) difficultySelect.value = '';
        fetchProjects();
      });
    }
  }

  // Interactive Cybersecurity Awareness Quiz
  const quizForm = document.getElementById('awareness-quiz');
  const quizResult = document.getElementById('quiz-result');
  if (quizForm && quizResult) {
    const answers = { q1: 'b', q2: 'c', q3: 'a', q4: 'b', q5: 'c' };
    quizForm.addEventListener('submit', (e) => {
      e.preventDefault();
      let score = 0;
      const total = Object.keys(answers).length;
      for (const [key, correct] of Object.entries(answers)) {
        const selected = quizForm.querySelector(`input[name="${key}"]:checked`);
        if (selected && selected.value === correct) score += 1;
      }
      const pct = Math.round((score / total) * 100);
      const msg = score === total
        ? 'Outstanding! You have strong cybersecurity awareness.'
        : score >= 3
          ? 'Good job! Review the learning resources above to sharpen your skills.'
          : 'Keep learning! Check the Cyberattack Explanations and Online Safety Guidelines above.';
      quizResult.innerHTML = `
        <div class="flash ${score >= 3 ? 'flash-success' : 'flash-info'}" style="position:static;margin-top:1rem;">
          <strong>Score: ${score}/${total} (${pct}%)</strong> — ${msg}
        </div>`;
    });
  }

  // Auth tab switcher
  const authTabs = document.querySelectorAll('.auth-tab');
  const loginForm = document.getElementById('login-form');
  const registerForm = document.getElementById('register-form');
  if (authTabs.length && loginForm && registerForm) {
    authTabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        authTabs.forEach((t) => t.classList.remove('active'));
        tab.classList.add('active');
        const target = tab.dataset.tab;
        loginForm.style.display = target === 'login' ? 'block' : 'none';
        registerForm.style.display = target === 'register' ? 'block' : 'none';
      });
    });
  }
});
