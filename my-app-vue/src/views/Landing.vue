<template>
  <div class="trust-landing">
    <!-- Hero Section -->
    <section class="hero-section">
      <div class="container">
        <div class="hero-content">
          <div class="hero-badge">
            <span class="badge-trust">✨ اعتماد شما، اولویت ما</span>
          </div>
          <h1 class="hero-title">
            <span class="trust-gradient">HeramFlow</span>
            <br />مدیریت با اعتماد
          </h1>
          <p class="hero-description">
            پلتفرم حرفه‌ای مدیریت تسک‌ها با تمرکز بر امنیت، سرعت و تجربه کاربری بین‌نظیر
          </p>
          <div class="hero-buttons">
            <router-link to="/register" class="btn-primary btn-large">شروع کنید 💙</router-link>
            <button class="btn-secondary btn-large">مشاهده دمو</button>
          </div>
        </div>
      </div>
    </section>

    <!-- Features -->
    <section class="features-section">
      <div class="container">
        <div class="section-header">
          <h2 class="section-title trust-gradient">چرا به HeramFlow اعتماد کنید؟</h2>
          <p class="section-subtitle">ویژگی‌هایی که اعتماد شما را جلب می‌کند</p>
        </div>
        
        <div class="features-grid">
          <div class="glass-card feature-card">
            <div class="feature-icon">🔒</div>
            <h3>امنیت بالا</h3>
            <p>داده‌های شما با استانداردهای پیشرفته محافظت می‌شوند</p>
          </div>
          
          <div class="glass-card feature-card">
            <div class="feature-icon">⚡</div>
            <h3>سرعت برق‌آسا</h3>
            <p>پاسخگویی آنی و تجربه کاربری روان بدون تأخیر</p>
          </div>
          
          <div class="glass-card feature-card">
            <div class="feature-icon">💎</div>
            <h3>پشتیبانی حرفه‌ای</h3>
            <p>تیم پشتیبانی ما ۲۴/۷ آماده پاسخگویی است</p>
          </div>
          
          <div class="glass-card feature-card">
            <div class="feature-icon">📊</div>
            <h3>گزارش‌های پیشرفته</h3>
            <p>تحلیل دقیق عملکرد و بهره‌وری شما</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Trust Stats -->
    <section class="stats-section">
      <div class="container">
        <div class="stats-grid">
          <div class="stat-card glass-card">
            <div class="stat-number trust-gradient">10K+</div>
            <div class="stat-label">کاربران فعال</div>
          </div>
          <div class="stat-card glass-card">
            <div class="stat-number trust-gradient">98%</div>
            <div class="stat-label">رضایت کاربران</div>
          </div>
          <div class="stat-card glass-card">
            <div class="stat-number trust-gradient">24/7</div>
            <div class="stat-label">پشتیبانی</div>
          </div>
          <div class="stat-card glass-card">
            <div class="stat-number trust-gradient">99.9%</div>
            <div class="stat-label">زمان اتصال</div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="cta-section">
      <div class="container">
        <div class="cta-card glass-card">
          <h2 class="trust-gradient">به خانواده HeramFlow بپیوندید</h2>
          <p>امروز شروع کنید و تفاوت را احساس کنید</p>
          <router-link to="/register" class="btn-primary btn-large">شروع کنید 💙</router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.trust-landing {
  min-height: 100vh;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.hero-section {
  min-height: 85vh;
  display: flex;
  align-items: center;
  text-align: center;
}

.badge-trust {
  display: inline-block;
  padding: 6px 20px;
  background: rgba(59, 130, 246, 0.1);
  border: 1px solid rgba(59, 130, 246, 0.3);
  border-radius: 60px;
  font-size: 14px;
  color: #2563eb;
  font-weight: 600;
}

.hero-title {
  font-size: 52px;
  font-weight: 800;
  margin: 24px 0 20px;
  line-height: 1.2;
  color: #0f172a;
}

.trust-gradient {
  background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  font-size: 60px;
}

.hero-description {
  font-size: 18px;
  color: #334155;
  max-width: 600px;
  margin: 0 auto 32px;
  line-height: 1.6;
}

.hero-buttons {
  display: flex;
  gap: 16px;
  justify-content: center;
  flex-wrap: wrap;
}

.btn-large {
  padding: 14px 36px;
  font-size: 16px;
}

.features-section {
  padding: 80px 0;
}

.section-header {
  text-align: center;
  margin-bottom: 60px;
}

.section-title {
  font-size: 42px;
  font-weight: 700;
  margin-bottom: 12px;
}

.section-subtitle {
  color: #334155;
  font-size: 18px;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
}

.feature-card {
  text-align: center;
  padding: 40px 28px;
}

.feature-icon {
  font-size: 56px;
  margin-bottom: 20px;
}

.feature-card h3 {
  font-size: 22px;
  font-weight: 600;
  margin-bottom: 12px;
  color: #0f172a;
}

.feature-card p {
  color: #334155;
  line-height: 1.6;
}

.stats-section {
  padding: 60px 0;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 30px;
}

.stat-card {
  text-align: center;
  padding: 40px 24px;
}

.stat-number {
  font-size: 42px;
  font-weight: 800;
  margin-bottom: 8px;
}

.stat-label {
  color: #334155;
  font-size: 14px;
  font-weight: 500;
}

.cta-section {
  padding: 80px 0;
}

.cta-card {
  text-align: center;
  padding: 60px 40px;
  background: rgba(59, 130, 246, 0.05);
  border: 1px solid rgba(59, 130, 246, 0.2);
}

.cta-card h2 {
  font-size: 36px;
  font-weight: 700;
  margin-bottom: 16px;
}

.cta-card p {
  color: #334155;
  margin-bottom: 32px;
  font-size: 18px;
}

@media (max-width: 768px) {
  .hero-title {
    font-size: 32px;
  }
  
  .trust-gradient {
    font-size: 38px;
  }
  
  .section-title {
    font-size: 32px;
  }
  
  .features-grid {
    grid-template-columns: 1fr;
  }
  
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>