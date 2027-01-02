# 📚 Kategori Kataloğu (CATEGORIES)

Bu belge, AI coding agent ekosistemindeki yüksek etkili skill, kural (rule), workflow, hafıza (memory), MCP sunucusu ve otonom ajan framework repolarını **15 ana ve niş kategoride** detaylandırır. Her girişte desteklenen araçlar, temel odak noktası ve öne çıkan alt skill/modüller yer alır.

> ⬅️ Ana sayfaya dönmek için: [README.md](./README.md) | 🛠️ Kurulum yolları için: [install-guide.md](./install-guide.md)

---

## 📑 Kategori Haritası

1. [Çekirdek Agent Skill Koleksiyonları (Multi-purpose & Awesome Lists)](#1-çekirdek-agent-skill-koleksiyonları-multi-purpose--awesome-lists)
2. [Yazılım Mimarisi, Kod Kalitesi & TDD (Test-Driven Development)](#2-yazılım-mimarisi-kod-kalitesi--tdd-test-driven-development)
3. [C/C++, Sistem Programlama & Bellek Güvenliği](#3-cc-sistem-programlama--bellek-güvenliği)
4. [Full-Stack, Backend & DevOps](#4-full-stack-backend--devops)
5. [Frontend, UI/UX, Görsel & 3D](#5-frontend-uiux-görsel--3d)
6. [Güvenlik & Kod Denetimi](#6-güvenlik--kod-denetimi)
7. [Bağlam (Context), Hafıza (Memory) & Token Optimizasyonu](#7-bağlam-context-hafıza-memory--token-optimizasyonu)
8. [Harici Araç & MCP Entegrasyonları](#8-harici-araç--mcp-entegrasyonları)
9. [Startup Ürün Doğrulama, Sentetik Kullanıcı & Çoklu-Persona Testi](#9-startup-ürün-doğrulama-sentetik-kullanıcı--çoklu-persona-testi)
10. [Çoklu-Ajan Orkestrasyon Framework'leri (Multi-Agent Frameworks & SDKs)](#10-çoklu-ajan-orkestrasyon-frameworkleri-multi-agent-frameworks--sdks)
11. [Otonom Tarayıcı, Bilgisayar Kullanımı & Web Veri Çıkarma](#11-otonom-tarayıcı-bilgisayar-kullanımı--web-veri-çıkarma)
12. [Otonom Kodlama Ajanları & Güvenli Kod Sandbox'ları](#12-otonom-kodlama-ajanları--güvenli-kod-sandboxları)
13. [Derin Araştırma & Sektörel Niş Ajanlar](#13-derin-araştırma--sektörel-niş-ajanlar)
14. [Ajan Değerlendirme, Gözlemlenebilirlik & Korumalar](#14-ajan-değerlendirme-gözlemlenebilirlik--korumalar)
15. [Sesli, Görsel & Gerçek Zamanlı Ajanlar](#15-sesli-görsel--gerçek-zamanlı-ajanlar)

---

## 1. Çekirdek Agent Skill Koleksiyonları (Multi-purpose & Awesome Lists)

Birden fazla disiplini kapsayan resmi skill paketleri, açık `SKILL.md` standardı, paket yöneticileri ve en büyük topluluk dizinleri.

### [anthropics/skills](https://github.com/anthropics/skills)
- **Desteklenen Araçlar:** Claude Code, Antigravity, Cursor, Codex, Gemini CLI (`SKILL.md` uyumlu tüm araçlar)
- **Açıklama:** Anthropic tarafından yayınlanan resmi Agent Skills deposu. Belge üretiminden arayüz tasarımına ve yeni skill yazımına kadar referans kalitede örnekler sunar.
- **Öne Çıkan Skill'ler:**
  - `skill-creator` — Yeni ve yüksek kaliteli `SKILL.md` paketleri tasarlama ve değerlendirme rehberi.
  - `mcp-builder` — TypeScript ve Python ile standartlara uygun MCP sunucusu geliştirme skill'i.
  - `docx`, `pdf`, `pptx`, `xlsx` — Ofis belgelerini programatik olarak oluşturma, düzenleme ve doğrulama.
  - `frontend-design` — Yüksek estetikli, jenerik olmayan üretim seviyesi arayüz üretimi.

### [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) *(Ayna: [worldflowai/everything-claude-code](https://github.com/worldflowai/everything-claude-code))*
- **Desteklenen Araçlar:** Claude Code, Antigravity (plugin olarak), Cursor, Codex
- **Açıklama:** Yalnızca statik talimatlar değil; skill'ler, uzman alt-agent'lar (subagents), yaşam döngüsü hook'ları ve evrensel mühendislik kurallarını birleştiren tam kapsamlı bir agent harness ekosistemi.
- **Öne Çıkan Skill'ler & Modüller:**
  - `verification-loop` — Derleme, tip kontrolü, lint, test, güvenlik ve diff doğrulama döngüsü.
  - `orchestrate` — Paralel ve sıralı çoklu-agent iş akışları.
  - `coding-standards` — TypeScript, JavaScript, React ve Node.js için evrensel standartlar.
  - `build-fix` — Minimal ve hedefli diff'lerle derleme/tip hatalarını çözme.

### [sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills)
- **Desteklenen Araçlar:** Antigravity, Claude Code, Cursor, Gemini CLI, Codex
- **Açıklama:** 900'den fazla topluluk ve resmi skill'i tek bir standart altında toplayan devasa paket ve interaktif CLI yükleyicisi (`npx antigravity-awesome-skills`).
- **Öne Çıkan Skill'ler:**
  - Çoklu dil ve framework şablonları (Full-Stack, DevOps, Sistem Programlama, Mobil).
  - Paket/profil bazlı seçici kurulum (tüm skill'leri değil yalnızca projeye uygun olanları yükleme).

### [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- **Desteklenen Araçlar:** Claude Code, Antigravity, Codex
- **Açıklama:** Topluluk tarafından aktif olarak güncellenen, dokümantasyon, geliştirme, veri analizi, otomasyon ve iş akışı kategorilerinde derlenmiş ana awesome listesi.
- **Öne Çıkan Bölümler:** Document Processing, Development & Code Tools, Data & Analysis, Workflow Automation.

### [agentskills/agentskills](https://github.com/agentskills/agentskills) & [vercel-labs/skills](https://github.com/vercel-labs/skills)
- **Desteklenen Araçlar:** Tüm `SKILL.md` uyumlu agent'lar (`npx skills`)
- **Açıklama:** `agentskills/agentskills`, araçlar arası taşınabilir açık `SKILL.md` formatının resmi spesifikasyonudur. `vercel-labs/skills` ise bu ekosistemin CLI paket yöneticisi (`npx skills find`, `npx skills add`) olarak çalışır.
- **Öne Çıkan Özellikler:** Kilit dosyası (lockfile) benzeri tekrarlanabilir kurulum, `.agents/skills/` dizinine doğrudan enjeksiyon.

### [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) & [wshobson/agents](https://github.com/wshobson/agents)
- **Desteklenen Araçlar:** Claude Code, Cursor, Codex, GitHub Copilot, Antigravity
- **Açıklama:** `VoltAgent/awesome-agent-skills`, 1000+ resmi ve topluluk skill'ini tek indekste toplar. `wshobson/agents` ise Markdown ile tek seferde yazılan skill ve subagent tanımlarını farklı IDE/CLI formatlarına otomatik dönüştüren çoklu-harness pazarıdır.

### [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) & [github/awesome-copilot](https://github.com/github/awesome-copilot)
- **Desteklenen Araçlar:** Cursor (`.cursorrules` / `.cursor/rules/*.mdc`), GitHub Copilot (`.github/copilot-instructions.md`)
- **Açıklama:** IDE özelinde en yaygın iki kural ve talimat deposu. Dil, framework, test ve mimari bazında yüzlerce hazır kural dosyası içerir.

### [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)
- **Desteklenen Araçlar:** Claude Code
- **Açıklama:** Slash command'ler, `CLAUDE.md` şablonları, hook örnekleri ve üçüncü parti eklentiler için referans topluluk dizini.

### [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- **Desteklenen Araçlar:** Claude Code, Cursor, Gemini CLI, Antigravity, Codex
- **Açıklama:** Üretim seviyesi mühendislik uygulamalarını, performans optimizasyonlarını ve temiz kod pratiklerini çapraz uyumlu `SKILL.md` paketleri olarak sunan popüler koleksiyon.

### [mattpocock/skills](https://github.com/mattpocock/skills)
- **Desteklenen Araçlar:** Claude Code, Cursor, Codex, Antigravity
- **Açıklama:** TypeScript uzmanlığı, "anti-slop" mühendislik disiplini, temiz kod mimarisi ve yapılandırılmış çıktı üretimi üzerine odaklanan, toplulukta en çok yıldızlanan kişisel skill paketlerinden biri.

### [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
- **Desteklenen Araçlar:** Claude Code
- **Açıklama:** Reddit ve geliştirici topluluklarında sıkça referans gösterilen; özel komutlar, hook mimarisi, alt-agent (subagent) yönetimi ve pratik iş akışlarını örnekleyen kapsamlı rehber deposu.

### [sanjeed5/awesome-cursor-rules-mdc](https://github.com/sanjeed5/awesome-cursor-rules-mdc)
- **Desteklenen Araçlar:** Cursor IDE (`.cursor/rules/*.mdc`)
- **Açıklama:** Eski `.cursorrules` yerine modern, kapsam-bazlı (glob-scoped) `.mdc` kurallarına odaklanan; Clean Code, DDD ve dil/framework bazlı modüler kural koleksiyonu.

### [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) & [openai/codex](https://github.com/openai/codex)
- **Desteklenen Araçlar:** Gemini CLI, OpenAI Codex CLI
- **Açıklama:** İki büyük açık kaynaklı terminal coding agent'ı. Her ikisi de proje kökünde talimat dosyalarını (`GEMINI.md`, `AGENTS.md`), MCP sunucularını ve açık `SKILL.md` paketlerini yerel olarak destekler.

---

## 2. Yazılım Mimarisi, Kod Kalitesi & TDD (Test-Driven Development)

Kod yazmadan önce tasarım, spesifikasyon, test odaklı geliştirme (RED → GREEN → REFACTOR) ve sistematik doğrulama disiplinini agent'a kazandıran repolar.

### [obra/superpowers](https://github.com/obra/superpowers) *(Topluluk skill'leri: [obra/superpowers-skills](https://github.com/obra/superpowers-skills))*
- **Desteklenen Araçlar:** Claude Code, Cursor, Codex, Antigravity
- **Açıklama:** AI coding agent'ların "hemen kod yazıp bozma" eğilimini kıran, baştan sona mühendislik disiplini uygulayan en popüler metodoloji ve skill kütüphanesi.
- **Öne Çıkan Skill'ler:**
  - `brainstorming` — Kodlamadan önce gereksinimleri ve alternatif mimarileri netleştirme.
  - `writing-plans` & `executing-plans` — Adım adım doğrulanabilir uygulama planı üretme ve yürütme.
  - `test-driven-development` — Önce başarısız test (RED), sonra en sade çözüm (GREEN), ardından temizlik (REFACTOR).
  - `systematic-debugging` — Tahmin yürütmek yerine kök neden (root-cause) analiziyle hata ayıklama.
  - `verification-before-completion` — Kanıt olmadan "tamamlandı" demeyi yasaklayan son doğrulama kapısı.

### [github/spec-kit](https://github.com/github/spec-kit)
- **Desteklenen Araçlar:** GitHub Copilot, Claude Code, Cursor, Gemini CLI, Codex
- **Açıklama:** GitHub'ın resmi **Spec-Driven Development (SDD)** araç seti. Büyük özelliklerin belirsiz prompt'lar yerine yapılandırılmış spesifikasyonlardan türetilmesini sağlar.
- **Öne Çıkan Akışlar:** `constitution` (proje anayasası), `specify` (gereksinim belgesi), `plan` (teknik mimari), `tasks` (atomik görev listesi).

### [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)
- **Desteklenen Araçlar:** Claude Code, Cursor, Gemini CLI, Codex, Windsurf
- **Açıklama:** *Breakthrough Method for Agile AI-Driven Development*. Analist, Ürün Yöneticisi (PM), Mimar, Scrum Master ve Geliştirici rollerini ayrı agent personelleri olarak orkestre eder.
- **Öne Çıkan Modüller:** PRD şablonları, mimari doküman üretimi, story-bazlı geliştirme döngüsü.

### [diet103/claude-code-infrastructure-showcase](https://github.com/diet103/claude-code-infrastructure-showcase)
- **Desteklenen Araçlar:** Claude Code
- **Açıklama:** Skill'lerin manuel çağrılması yerine `UserPromptSubmit` ve dosya düzenleme hook'larıyla **otomatik tetiklenmesini (auto-activating skills)** gösteren referans üretim mimarisi.
- **Öne Çıkan Kalıplar:** `skill-rules.json` tetikleme motoru, dev-docs plan/context/tasks şablonları, post-edit lint/typecheck hook'ları.

### [eyaltoledano/claude-task-master](https://github.com/eyaltoledano/claude-task-master)
- **Desteklenen Araçlar:** Cursor, Claude Code, Windsurf, Roo Code
- **Açıklama:** PRD dosyalarını bağımlılık grafiği içeren alt görevlere bölen, karmaşıklık analizi yapan ve agent'ın sıradaki görevi bağlam kaybetmeden ilerletmesini sağlayan MCP & CLI sistemi.

### [garrytan/gstack](https://github.com/garrytan/gstack)
- **Desteklenen Araçlar:** Claude Code, Codex
- **Açıklama:** Y Combinator CEO'su Garry Tan tarafından geliştirilen; ürün fikrinden canlıya almaya kadar tüm teslimat döngüsünü yapılandıran görüşlü (opinionated) mühendislik skill ve komut seti.
- **Öne Çıkan Komutlar:** `/office-hours` (problem çerçeveleme), `/plan-ceo-review` & `/plan-eng-review` (plan/mimari baskı testi), `/review` (kod inceleme), `/qa` (otomatik tarayıcı QA).

### [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)
- **Desteklenen Araçlar:** Claude Code, Codex
- **Açıklama:** Uzun geliştirme oturumlarında ortaya çıkan **bağlam çürümesini (context rot)** önlemek için tasarlanmış hafif spec-driven geliştirme ve meta-prompting sistemi.
- **Öne Çıkan Yaklaşım:** Büyük görevleri fazlara ve yol haritalarına böler; ağır uygulama işlerini taze bağlam penceresine sahip izole alt-agent'lara devrederek ana oturumu temiz tutar.

### [dadbodgeoff/drift](https://github.com/dadbodgeoff/drift)
- **Desteklenen Araçlar:** CLI & MCP (Cursor, Claude Code, Antigravity)
- **Açıklama:** Mevcut kod tabanını tarayarak 150'den fazla proje-özgü mimari kalıbı ve hata yönetimi stilini çıkarır; agent'ın proje konvansiyonlarından sapmasını (AI drift) önleyen yapılandırılmış bağlam sunar.

### [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) *(TDD & Kalite Modülleri)*
- **Öne Çıkan Skill'ler:** `tdd-workflow` (%80+ kapsama hedefi), `code-review` (önem derecesine göre bulgu raporlama), `eval-harness` (Eval-Driven Development ve `pass@k` metrikleri).

---

## 3. C/C++, Sistem Programlama & Bellek Güvenliği

LLM'lerin en sık hata yaptığı düşük seviyeli bellek yönetimi, tanımsız davranış (UB), ham işaretçiler (raw pointers) ve derleyici/statik analiz entegrasyonuna odaklanan kaynaklar.

### [trailofbits/skills](https://github.com/trailofbits/skills)
- **Desteklenen Araçlar:** Claude Code, Codex, Antigravity
- **Açıklama:** Trail of Bits güvenlik araştırmacıları tarafından hazırlanan; C/C++, Rust ve sistem yazılımlarında bellek bozulması (use-after-free, buffer overflow, double-free) ve statik analiz odaklı skill koleksiyonu.
- **Öne Çıkan Skill'ler:**
  - CodeQL ve Semgrep ile sistem kodu zafiyet taraması.
  - Güvenli bellek yönetimi ve tehlikeli API (`strcpy`, `sprintf`, ham `new`/`delete`) denetimi.
  - Fuzzing ve sınır koşulu (boundary condition) doğrulama iş akışları.

### [oraios/serena](https://github.com/oraios/serena) *(C/C++ & Rust LSP Entegrasyonu)*
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar (Claude Code, Cursor, Antigravity, Codex)
- **Açıklama:** `clangd` ve `rust-analyzer` gibi Language Server Protocol (LSP) sunucularını MCP üzerinden agent'a bağlar. Büyük C/C++ projelerinde tüm header/source dosyalarını okumak yerine sembol tanımı, çağrı grafiği (references) ve güvenli refaktöring sağlar.
- **Öne Çıkan Yetenekler:** `find_symbol`, `find_referencing_symbols`, `replace_symbol_body` ile tip-güvenli düzenleme.

### [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) *(C/C++, Rust & Embedded Kuralları)*
- **Desteklenen Araçlar:** Cursor IDE (diğer araçlara `AGENTS.md` / `SKILL.md` olarak uyarlanabilir)
- **Açıklama:** Modern C++20/23, CMake, Embedded C ve Rust için toplulukça test edilmiş kural dosyalarını barındırır.
- **Öne Çıkan Kural Kalıpları:**
  - **RAII & Smart Pointers:** Ham `new`/`delete` yasağı; `std::unique_ptr`, `std::shared_ptr`, `std::span` ve `std::string_view` zorunluluğu.
  - **Derleyici Bayrakları:** `-Wall -Wextra -Werror -Wpedantic -Wshadow` altında sıfır uyarı (zero-warning) şartı.
  - **Statik & Dinamik Doğrulama:** `compile_commands.json` ile `clang-tidy`, test aşamasında `Valgrind --leak-check=full --error-exitcode=1` ve `-fsanitize=address,undefined` (ASan/UBSan) çalıştırma.

### [sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills) *(Sistem Programlama & Bellek Güvenliği Paketleri)*
- **Desteklenen Araçlar:** Antigravity, Claude Code, Cursor, Gemini CLI
- **Açıklama:** C/C++ performans profilleme, bellek sızıntısı ayıklama, concurrency/lock-free veri yapıları ve Rust ownership/lifetime desenleri için modüler `SKILL.md` şablonları içerir.

### [github/awesome-copilot](https://github.com/github/awesome-copilot) *(C++ & Systems Instructions)*
- **Desteklenen Araçlar:** GitHub Copilot, Çoklu Agent
- **Açıklama:** Modern C++ standartları, CMake yapılandırması ve güvenli sistem çağrısı (syscall) sarmalayıcıları için yeniden kullanılabilir talimat dosyaları sunar.

---

## 4. Full-Stack, Backend & DevOps

TypeScript, Node.js, NestJS, Prisma, PostgreSQL, Supabase, Docker ve bulut altyapısı için güncel dokümantasyon ve üretim kalıpları.

### [supabase/agent-skills](https://github.com/supabase/agent-skills)
- **Desteklenen Araçlar:** Claude Code, Cursor, Antigravity, Codex (`npx skills add supabase/agent-skills`)
- **Açıklama:** Supabase'in resmi agent skill paketi. AI modellerinin eski veya güvensiz Supabase/PostgreSQL kodu üretmesini engeller.
- **Öne Çıkan Skill'ler:**
  - `postgres-best-practices` — İndeksleme, sorgu optimizasyonu, bağlantı havuzu (connection pooling) ve şema tasarımı.
  - **Row-Level Security (RLS)** politikaları, Edge Functions ve SSR Auth (Next.js) entegrasyonu.

### [prisma/skills](https://github.com/prisma/skills)
- **Desteklenen Araçlar:** Tüm `SKILL.md` uyumlu agent'lar (`npx skills add prisma/skills`)
- **Açıklama:** Prisma ekibinin resmi skill koleksiyonu. ORM şema modelleme, güvenli migrasyon (migration) akışları ve Prisma Postgres dağıtımı konusunda agent'a güncel rehberlik sağlar.
- **Öne Çıkan Skill'ler:** İlişkisel şema tasarımı, sıfır kesintili (zero-downtime) migrasyonlar, tip-güvenli Prisma Client kullanımı.

### [cloudflare/skills](https://github.com/cloudflare/skills)
- **Desteklenen Araçlar:** Claude Code, Copilot, Cursor, Antigravity
- **Açıklama:** Cloudflare Workers, Durable Objects, KV, R2, D1, Pages ve `wrangler` CLI iş akışları için resmi skill kütüphanesi.
- **Öne Çıkan Skill'ler:** Edge API geliştirme, yerel simülasyon/debugging, güvenli Worker yapılandırması.

### [stripe/ai](https://github.com/stripe/ai)
- **Desteklenen Araçlar:** Claude Code, Cursor, MCP destekli tüm agent'lar
- **Açıklama:** Ödeme sistemleri, abonelik (billing), Stripe Checkout ve webhook doğrulaması için Stripe'ın resmi skill, eklenti ve uzak MCP (`https://mcp.stripe.com`) deposu.

### [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) *(Backend & DevOps Modülleri)*
- **Öne Çıkan Skill'ler:**
  - `backend-patterns` — Node.js, Express, NestJS ve Next.js API route mimarisi, hata yönetimi, önbellekleme (caching) ve katmanlı servis tasarımı.
  - Veritabanı migrasyon doğrulaması, multi-stage Docker build ve CI/CD kontrol listeleri.

### [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) *(NestJS, TypeScript, Docker & K8s)*
- **Öne Çıkan Kural Setleri:**
  - NestJS modül/controller/service ayrımı, `class-validator` DTO doğrulama ve Swagger/OpenAPI standartları.
  - Güvenli multi-stage `Dockerfile`, `docker-compose` sağlık kontrolleri (healthchecks) ve Kubernetes manifest kuralları.

---

## 5. Frontend, UI/UX, Görsel & 3D

React, Next.js, Tailwind CSS, bileşen kütüphaneleri, 3D WebGL (Three.js) sahneleri ve mimari diyagram üretimine odaklanan skill ve MCP araçları.

### [fibonacci-color-palette (Yerel Skill)](./skills/fibonacci-color-palette/SKILL.md)
- **Desteklenen Araçlar:** Antigravity, Claude Code, Cursor, Gemini CLI, Codex (`SKILL.md` standardı)
- **Açıklama:** Tek bir marka renginden (Hue `H°`) HSB renk uzayında Fibonacci sayıları (`5, 55, 89, 100`) ve `+144°` altın açı dönüşüyle uyumlu açık/koyu tema ve tek odaklı CTA vurgu paleti üreten yerel tasarım skill'i.

### [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
- **Desteklenen Araçlar:** Claude Code, Cursor, Antigravity, Codex (`npx skills add vercel-labs/agent-skills`)
- **Açıklama:** Vercel mühendislik ekibinin React ve Next.js için yayınladığı resmi performans ve tasarım skill'leri.
- **Öne Çıkan Skill'ler:**
  - `react-best-practices` — Waterfall eliminasyonu, bundle boyutu azaltma, Server/Client Component sınırları ve re-render optimizasyonu.
  - `web-design-guidelines` — Erişilebilirlik (a11y), kontrast, klavye navigasyonu ve arayüz denetimi.
  - `vercel-optimize` — Dağıtım maliyet ve hız optimizasyonu.

### [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **Desteklenen Araçlar:** Claude Code, Cursor, Antigravity, Codex
- **Açıklama:** Agent'ların sıradan "AI üretimi" şablon arayüzler yerine bilinçli tasarım kararları almasını sağlayan tasarım zekâsı skill'i.
- **Öne Çıkan Özellikler:** Sektöre göre renk paleti ve font eşleştirme matrisleri, tasarım sistemi kuralları, Tailwind/React/Vue uyumlu bileşen prensipleri.

### [anthropics/skills](https://github.com/anthropics/skills) *(Frontend & Görsel Tasarım)*
- **Öne Çıkan Skill'ler:**
  - `frontend-design` — Güçlü tipografi, bilinçli boşluk kullanımı ve mikro-etkileşimlerle yüksek kaliteli arayüzler.
  - `canvas-design` & `algorithmic-art` — Görsel kompozisyonlar, posterler ve p5.js tabanlı üretken sanat.

### [Jpisnice/shadcn-ui-mcp-server](https://github.com/Jpisnice/shadcn-ui-mcp-server) *(ve Resmi `shadcn@latest mcp init`)*
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** Agent'ın shadcn/ui bileşen kayıt defterini (registry) doğrudan taramasını, blokları incelemesini ve projeye uyumlu Tailwind/React bileşenleri eklemesini sağlar.

### [excalidraw/excalidraw-mcp](https://github.com/excalidraw/excalidraw-mcp) *(ve [yctimlin/mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw))*
- **Desteklenen Araçlar:** Claude Desktop, Claude Code, Cursor, Antigravity
- **Açıklama:** Resmi Excalidraw MCP uygulaması ve canlı yerel tuval (canvas) destekli topluluk sürümü. Mimari şemaları, akış diyagramlarını ve wireframe'leri etkileşimli olarak çizdirmeye yarar.

### [hustcc/mcp-mermaid](https://github.com/hustcc/mcp-mermaid)
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** Flowchart, Sequence, Class, ER ve State diyagramlarını Mermaid sözdizimiyle üretip görsel (PNG/SVG) olarak dışa aktaran MCP sunucusu.

### [DmitriyGolub/threejs-devtools-mcp](https://github.com/DmitriyGolub/threejs-devtools-mcp) & [deya-0x/ThreeJSMCP](https://github.com/deya-0x/ThreeJSMCP)
- **Desteklenen Araçlar:** Claude Code, Cursor, Antigravity
- **Açıklama:** `threejs-devtools-mcp`, canlı Three.js sahnelerini inceleyip ışık, materyal ve shader ayarlarını gerçek zamanlı düzenleyip koda dönüştürür. `ThreeJSMCP` ise Three.js API ve kavramları üzerinde yapılandırılmış arama sağlar.

---

## 6. Güvenlik & Kod Denetimi

OWASP Top 10, statik uygulama güvenlik testi (SAST), gizli anahtar (secret) sızıntı önleme ve agent skill tedarik zinciri güvenliği.

### [trailofbits/skills](https://github.com/trailofbits/skills) *(ve [trailofbits/skills-curated](https://github.com/trailofbits/skills-curated))*
- **Desteklenen Araçlar:** Claude Code, Codex, Antigravity
- **Açıklama:** Siber güvenlik denetim metodolojilerini doğrudan coding agent'a kazandıran en saygın açık kaynak güvenlik skill deposu.
- **Öne Çıkan Skill'ler:** Tehdit modelleme, statik analiz (CodeQL, Semgrep), kriptografik hata tespiti, akıllı sözleşme ve sistem güvenliği denetimleri.

### [semgrep/mcp](https://github.com/semgrep/mcp)
- **Desteklenen Araçlar:** Claude Code, Cursor, Antigravity, Copilot (MCP)
- **Açıklama:** Semgrep'in resmi MCP sunucusu. Agent'ın yazdığı kodu anında OWASP ve özel SAST kurallarıyla taramasını ve bulguları kök nedenine göre düzeltmesini sağlar.
- **Öne Çıkan Araçlar:** `semgrep_scan`, `semgrep_scan_with_custom_rule`, güvenlik bulgusu bağlam sorgulama.

### [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) *(ve `gitleaks-mcp` entegrasyonları)*
- **Desteklenen Araçlar:** CLI, Git pre-commit hook'ları ve MCP destekli agent'lar
- **Açıklama:** Kaynak kodda, commit geçmişinde veya staged değişikliklerde unutulmuş API anahtarlarını, JWT secret'larını ve parolaları tespit eder. `--redact` bayrağıyla gizli değerleri LLM bağlam penceresine sızdırmadan raporlar.

### [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) *(Güvenlik Modülleri)*
- **Öne Çıkan Skill & Subagent'lar:**
  - `security-review` — Kimlik doğrulama, yetkilendirme, girdi doğrulama, SQLi/XSS/SSRF ve OWASP Top 10 kontrol listesi.
  - `security-reviewer` subagent — PR veya diff üzerinde bağımsız güvenlik denetimi yürüten uzman alt-agent.

### [cloudflare/skills](https://github.com/cloudflare/skills) *(Güvenlik & Denetim)*
- **Öne Çıkan Odak:** Edge güvenlik başlıkları (CSP, HSTS), en az ayrıcalık (least privilege) izin modeli ve güvenli API geçidi yapılandırmaları.

---

## 7. Bağlam (Context), Hafıza (Memory) & Token Optimizasyonu

Uzun oturumlarda bağlam taşmasını (context rot) önleyen, token maliyetini düşüren ve oturumlar arası kurumsal hafıza sağlayan araçlar.

### [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)
- **Desteklenen Araçlar:** Claude Code, Çoklu Agent
- **Açıklama:** Oturum sırasında yapılan önemli mimari kararları, hata çözümlerini ve dosya değişikliklerini yapay zekâ ile sıkıştırıp yerel veritabanında saklar; yeni oturumlarda yalnızca ilgili bağlamı otomatik enjekte eder.

### [oraios/serena](https://github.com/oraios/serena)
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** Agent'ın koca dosyaları baştan sona okuması yerine LSP üzerinden yalnızca ilgili sınıf/fonksiyon sembollerini çekmesini sağlar. Büyük monorepo'larda **%50–80'e varan token tasarrufu** ve daha yüksek düzenleme isabeti sunar; dahili proje hafızası (`write_memory` / `read_memory`) içerir.

### [yamadashy/repomix](https://github.com/yamadashy/repomix)
- **Desteklenen Araçlar:** Tüm LLM ve Coding Agent'lar (CLI + MCP)
- **Açıklama:** Tüm repoyu veya seçili dizinleri tek bir token-sayımlı XML/Markdown paketine sıkıştırır. `.gitignore` ve güvenlik filtreleri (Secretlint) ile gereksiz dosyaları dışarıda bırakarak mimari incelemeleri hızlandırır.

### [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) *(Bağlam & Öğrenme Modülleri)*
- **Öne Çıkan Skill'ler:**
  - `strategic-compact` — Rastgele otomatik sıkıştırma yerine görev aşamaları (araştırma → planlama → uygulama) arasında manuel ve kontrollü bağlam sıkıştırma önerir.
  - `continuous-learning` — Oturum sonunda tekrar eden hata çözümlerini ve proje kalıplarını kalıcı skill veya hafıza dosyalarına dönüştürür.
  - `checkpoint` — Mevcut durum, `git diff` özeti ve test sonuçlarıyla yapılandırılmış devir (handoff) notu oluşturur.

### [vanzan01/cursor-memory-bank](https://github.com/vanzan01/cursor-memory-bank)
- **Desteklenen Araçlar:** Cursor, Cline, Antigravity, Claude Code
- **Açıklama:** Depo içinde yapılandırılmış bir `memory-bank/` klasörü (`projectbrief.md`, `systemPatterns.md`, `techContext.md`, `activeContext.md`, `progress.md`) tutarak agent'ın her oturum başında proje bağlamını tutarlı biçimde yeniden kurmasını sağlayan popüler hafıza deseni.

### [steveyegge/beads](https://github.com/steveyegge/beads)
- **Desteklenen Araçlar:** Claude Code, Cursor, Codex, MCP
- **Açıklama:** Steve Yegge tarafından doğrudan AI coding agent'lar için geliştirilmiş, bağımlılık grafiği (dependency graph) destekli görev takipçisi ve kalıcı hafıza sistemi.
- **Öne Çıkan Özellikler:** Oturum sıkıştırması (compaction) sonrası agent'ların önceki kararları unutup kodu bozmasını ("compaction regression loop") önleyen hiyerarşik görev ve karar defteri.

### [ruvnet/ruflo](https://github.com/ruvnet/ruflo)
- **Desteklenen Araçlar:** Claude Code, Codex, MCP
- **Açıklama:** Tek oturumlu coding agent'ları paralel çalışan çoklu-agent sürülerine (swarm) dönüştüren açık kaynak orkestrasyon ve kalıcı hafıza platformu.
- **Öne Çıkan Özellikler:** Yerel vektör/SQLite tabanlı kalıcı hafıza (`AgentDB`), MCP sunucu entegrasyonu ve akıllı görev yönlendirmeyle token/maliyet optimizasyonu.

### [coleam00/context-engineering-intro](https://github.com/coleam00/context-engineering-intro)
- **Desteklenen Araçlar:** Claude Code, Cursor, Çoklu Agent
- **Açıklama:** "Doğru bilgiyi doğru zamanda bağlam penceresine verme" disiplini olan **Context Engineering** için katmanlı kural, şablon ve çalışma zamanı bağlamı başlangıç rehberi.

---

## 8. Harici Araç & MCP Entegrasyonları

Agent'ı GitHub, tarayıcı, veritabanı, güncel dokümantasyon, Slack ve otomasyon sistemlerine bağlayan Model Context Protocol (MCP) sunucuları.

### [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** MCP yönlendirme grubunun resmi referans sunucuları deposu. TypeScript ve Python SDK'ları ile güvenli temel entegrasyonlar sunar.
- **Öne Çıkan Sunucular:** `filesystem`, `git`, `fetch`, `memory` (bilgi grafiği), `sequential-thinking`, `time`.

### [github/github-mcp-server](https://github.com/github/github-mcp-server)
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** GitHub'ın Go ile yazılmış resmi MCP sunucusu. Agent'ın doğrudan Issue/PR açmasını, kod incelemesi yapmasını, GitHub Actions loglarını okumasını ve kod araması yürütmesini sağlar.

### [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** Microsoft'un resmi Playwright MCP sunucusu. Ekran görüntüsü (pixel) yerine hafif ve deterministik erişilebilirlik ağacı (accessibility snapshot) kullanarak web uygulamalarını test eder, form doldurur ve konsol/ağ hatalarını yakalar.

### [upstash/context7](https://github.com/upstash/context7)
- **Desteklenen Araçlar:** Claude Code, Cursor, Antigravity, Gemini CLI, Codex
- **Açıklama:** LLM'lerin eski eğitim verisine dayalı halüsinasyonlarını (outdated API) önlemek için kütüphane ve framework'lerin **güncel, sürüm-bazlı resmi dokümantasyonunu** minimum token ile bağlama enjekte eden MCP sunucusu.

### [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) & [tolkonepiu/best-of-mcp-servers](https://github.com/tolkonepiu/best-of-mcp-servers)
- **Desteklenen Araçlar:** Tüm MCP Destekli Agent'lar
- **Açıklama:** `awesome-mcp-servers`, Slack, Linear, Notion, PostgreSQL, Redis, AWS, Sentry, Jira ve yüzlerce SaaS/veritabanı entegrasyonunu kategorize eden en büyük topluluk kataloğudur. `best-of-mcp-servers` ise otomatik kalite skoru ve yıldız metrikleriyle sıralı liste sunar.

---

## 9. Startup Ürün Doğrulama, Sentetik Kullanıcı & Çoklu-Persona Testi

Startup fikirlerini, landing page'leri, fiyatlandırma sayfalarını ve yeni ürün akışlarını canlıya almadan önce onlarca veya binlerce farklı yapay zekâ personasına (sabırsız alıcı, ilk kez kullanan, şüpheci yatırımcı, erişilebilirlik ihtiyacı olan kullanıcı vb.) test ettirmek için kullanılan simülasyon motorları ve agent skill'leri.

### [666ghj/MiroFish](https://github.com/666ghj/MiroFish)
- **Desteklenen Araçlar:** Çoklu-Agent Sürü (Swarm) Simülasyon Motoru
- **Açıklama:** OASIS altyapısı üzerine kurulu, binlerce kalıcı hafızalı AI agent'ı (persona) aynı anda koşturarak ürün lansmanı, pazar tepkisi, fiyatlandırma ve kamuoyu senaryolarını simüle eden viral açık kaynak motor.
- **Öne Çıkan Kullanım:** Bir ürün duyurusu, yeni özellik veya iş modeli değişikliğini gerçek verilerle besleyip farklı kitle segmentlerinin olası tepkilerini önceden görmek.

### [microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe)
- **Desteklenen Araçlar:** Python / LLM Multi-Agent Persona Kütüphanesi
- **Açıklama:** Microsoft Research tarafından geliştirilen; belirli demografi, meslek, hedef ve kişilik özelliklerine sahip `TinyPerson` agent'larını sanal odak gruplarında (`TinyWorld`) bir araya getiren simülasyon aracı.
- **Öne Çıkan Kullanım:** Startup kavram doğrulama, odak grubu (focus group) mülakatları, reklam/landing page metni A/B testi ve yazılım/chatbot stres testi.

### [camel-ai/oasis](https://github.com/camel-ai/oasis)
- **Desteklenen Araçlar:** Açık Kaynak Sosyal Etkileşim Simülatörü (Python)
- **Açıklama:** *Open Agent Social Interaction Simulations*. 1 milyona kadar agent'ı destekleyen ölçeklenebilir mimarisiyle Reddit/X benzeri sosyal ortamlarda fikir yayılımını, viraliteyi ve grup dinamiklerini simüle eder (`MiroFish`'in temel motorudur).

### [langwatch/scenario](https://github.com/langwatch/scenario)
- **Desteklenen Araçlar:** Python, TypeScript, AI Agent & Uygulama Test Çatısı
- **Açıklama:** Klasik sabit E2E testleri yerine, gerçek kullanıcı gibi davranan sentetik kullanıcı agent'ları (user simulator agents) oluşturarak uygulamanızı veya AI ürününüzü çok adımlı senaryolarda uçtan uca test eden çerçeve.

### [travisseh/synthetic-user-feedback](https://github.com/travisseh/synthetic-user-feedback)
- **Desteklenen Araçlar:** Claude Code (`SKILL.md` + Tarayıcı Otomasyonu / Playwright MCP)
- **Açıklama:** Farklı demografik ve davranışsal profillere sahip sentetik kullanıcı personalarının web uygulamanızı canlı tarayıcıda gezmesini, takıldıkları UX/dönüşüm (conversion) engellerini anlatmasını ve yapılandırılmış sürtünme (friction) raporu üretmesini sağlayan Claude Code skill'i.

### [garrytan/gstack](https://github.com/garrytan/gstack) *(Startup Doğrulama & Tarayıcı QA Modülleri)*
- **Öne Çıkan Komutlar:** `/office-hours` (startup problem/çözüm sorgulaması), `/plan-ceo-review` (ürün ve pazar perspektifinden plan baskı testi) ve `/qa` (otomatik tarayıcı kullanıcı testi).

> ⚠️ **Küratör Notu:** Sentetik kullanıcı ve çoklu-persona testleri; bozuk akışları, belirsiz metinleri ve iç çelişkileri hızla yakalamak için mükemmeldir ancak gerçek müşteri görüşmelerinin (customer discovery) yerini tek başına tutmaz. Paralel persona sayısını artırırken token/maliyet sınırını kontrol altında tutmanız önerilir.

---

## 10. Çoklu-Ajan Orkestrasyon Framework'leri (Multi-Agent Frameworks & SDKs)

Hazır bir IDE ajanına skill eklemek yerine, sıfırdan kendi uygulamanızın içinde rol tabanlı otonom ajan ekipleri ve deterministik iş akışları inşa etmenizi sağlayan çekirdek framework ve SDK'lar.

### [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)
- **Dil / Ekosistem:** Python (MIT)
- **Açıklama:** Rol dağılımlı otonom ajan ekiplerini (`Crews`) ve olay güdümlü deterministik iş akışlarını (`Flows`) tek çatıda birleştiren en popüler çoklu-ajan orkestrasyon framework'lerinden biri.
- **Öne Çıkan Özellikler:** `expected_output` çıktı sözleşmeleri, `@start()`/`@listen()` akış kontrolü, Human-in-the-Loop (HITL) onay kapıları ve yerel/uzak `MCPServerAdapter` desteği.

### [microsoft/autogen](https://github.com/microsoft/autogen)
- **Dil / Ekosistem:** Python, .NET
- **Açıklama:** Microsoft Research'ün olay güdümlü (event-driven), dağıtık çoklu-ajan iletişim ve görev yürütme çatısı. Kod yürütme, ajanlar arası tartışma ve görsel stüdyo (`AutoGen Studio`) desteği sunar.

### [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
- **Dil / Ekosistem:** Python, TypeScript
- **Açıklama:** Durumlu (stateful) ve döngüsel grafik (graph) mimarisiyle uzun soluklu, kontrol edilebilir üretim seviyesi ajanlar geliştirmek için standart haline gelmiş orkestrasyon kütüphanesi.
- **Öne Çıkan Özellikler:** Zaman yolculuğu (time-travel debugging), kalıcı checkpoint'ler, akış (streaming) ve insan onayı duraklatmaları.

### [agno-agi/agno](https://github.com/agno-agi/agno)
- **Dil / Ekosistem:** Python
- **Açıklama:** Çok düşük bellek ve başlatma gecikmesiyle multimodal (metin, görsel, ses, video) ajanlar, hafıza, bilgi tabanı (RAG) ve çoklu-ajan takımları oluşturmaya odaklanan modern SDK.

### [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
- **Dil / Ekosistem:** Python
- **Açıklama:** OpenAI'nin hafif, üretim odaklı resmi çoklu-ajan SDK'sı. Ajanlar arası görev devri (`handoffs`), girdi/çıktı korumaları (`guardrails`), dahili izleme (tracing) ve MCP desteği sunar.

### [mastra-ai/mastra](https://github.com/mastra-ai/mastra)
- **Dil / Ekosistem:** TypeScript / Node.js
- **Açıklama:** TypeScript geliştiricileri için tasarlanmış tam kapsamlı AI ajan framework'ü. İş akışları (workflows), hafıza, RAG, değerlendirme (evals) ve MCP entegrasyonunu tek pakette sunar.

### [google/adk-python](https://github.com/google/adk-python)
- **Dil / Ekosistem:** Python (Google Agent Development Kit)
- **Açıklama:** Google'ın kod-öncelikli (code-first) ajan geliştirme kiti. Hiyerarşik çoklu-ajan orkestrasyonu, çift yönlü ses/video akışı, yerleşik değerlendirme ve MCP/A2A (Agent-to-Agent) protokol desteğine sahiptir.

### [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)
- **Dil / Ekosistem:** Python
- **Açıklama:** Pydantic ekibi tarafından geliştirilen, katı tip güvenliği (type-safe) ve yapılandırılmış çıktı doğrulaması üzerine kurulu modern Python ajan framework'ü.

---

## 11. Otonom Tarayıcı, Bilgisayar Kullanımı & Web Veri Çıkarma

Ajanların gerçek web tarayıcılarını tıklayıp form doldurmasını, masaüstü işletim sistemlerini kontrol etmesini ve web sayfalarını temiz LLM verisine dönüştürmesini sağlayan araçlar.

### [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **Desteklenen Araçlar:** REST API, Python/TS SDK, MCP
- **Açıklama:** Dinamik JavaScript sitelerini tarayıp LLM'ler ve ajanlar için tertemiz Markdown veya şema-uyumlu JSON verisine dönüştüren sektör standardı web veri motoru.

### [browser-use/browser-use](https://github.com/browser-use/browser-use)
- **Desteklenen Araçlar:** Python / Playwright Tabanlı Tarayıcı Ajanı
- **Açıklama:** Herhangi bir LLM'i DOM + görsel farkındalıkla gerçek bir tarayıcıya bağlayarak form doldurma, rezervasyon, veri toplama ve çok adımlı web otomasyonu yapmasını sağlar.

### [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai)
- **Desteklenen Araçlar:** Python / Açık Kaynak Crawler
- **Açıklama:** Tamamen yerel çalışabilen, yüksek hızlı ve düşük maliyetli LLM-dostu web tarama, içerik temizleme ve yapılandırılmış veri çıkarma aracı.

### [trycua/cua](https://github.com/trycua/cua)
- **Desteklenen Araçlar:** macOS / Linux Sanal Makineleri (Computer-Use Agents)
- **Açıklama:** Ajanların yalnızca tarayıcıyı değil, izole sanal makineler içinde tüm masaüstü işletim sistemini (fare, klavye, yerel uygulamalar) güvenli şekilde kullanabilmesi için açık kaynak **Computer-Use Agent (CUA)** altyapısı.

### [browserbase/stagehand](https://github.com/browserbase/stagehand) & [Skyvern-AI/skyvern](https://github.com/Skyvern-AI/skyvern)
- **Açıklama:** `stagehand`, Playwright kodu ile doğal dil ajan komutlarını (`act`, `extract`, `observe`) harmanlayan hibrit tarayıcı SDK'sıdır. `Skyvern` ise görsel + LLM tabanlı, kırılgan CSS seçicilerine bağımlı olmadan karmaşık kurumsal web iş akışlarını (fatura, form, MFA) otomatikleştirir.

---

## 12. Otonom Kodlama Ajanları & Güvenli Kod Sandbox'ları

Sadece yardımcı öneri vermekle kalmayıp bağımsız terminal, dosya sistemi ve izole bulut ortamlarında yazılım geliştiren otonom mühendislik ajanları ve sandbox motorları.

### [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)
- **Desteklenen Araçlar:** Docker Sandbox / Web UI / CLI
- **Açıklama:** Eski adıyla OpenDevin. Issue çözme, kod yazma, komut çalıştırma, tarayıcı testi ve Pull Request oluşturma süreçlerini izole konteynerlerde otonom yürüten açık kaynak yazılım mühendisliği platformu.

### [cline/cline](https://github.com/cline/cline)
- **Desteklenen Araçlar:** VS Code / MCP
- **Açıklama:** Her kritik adımda kullanıcı onayı alarak dosya düzenleyen, terminal komutu çalıştıran, tarayıcı açan ve MCP sunucularına bağlanan en popüler açık kaynak IDE kodlama ajanı.

### [Aider-AI/aider](https://github.com/Aider-AI/aider)
- **Desteklenen Araçlar:** Terminal / Git
- **Açıklama:** Repo haritası (repository map), otomatik Git commit ve lint/test doğrulama döngüsüyle neredeyse tüm yerel ve bulut LLM'lerle çalışan köklü terminal pair-programming aracı.

### [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent)
- **Desteklenen Araçlar:** CLI / GitHub Issues
- **Açıklama:** Princeton NLP ekibinin geliştirdiği; GitHub depolarındaki gerçek bug ve issue'ları otomatik teşhis edip yama (patch) üreten araştırma ve üretim odaklı SWE ajanı.

### [e2b-dev/e2b](https://github.com/e2b-dev/e2b)
- **Desteklenen Araçlar:** Python / TypeScript SDK (Cloud Sandboxes)
- **Açıklama:** AI ajanlarının ürettiği güvenilmeyen kodu (Python, Node.js, bash vb.) milisaniyeler içinde açılan izole Firecracker microVM sandbox'larında güvenle çalıştırmasını sağlayan altyapı.

---

## 13. Derin Araştırma & Sektörel Niş Ajanlar

Çok kaynaklı akademik/teknik derin araştırma (Deep Research) yapan ve finans/piyasa analizi gibi spesifik dikey alanlara odaklanan niş açık kaynak ajan sistemleri.

### [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **Desteklenen Araçlar:** Çoklu Model / MCP / CLI
- **Açıklama:** Web araması, MCP araçları ve sürekli yerel öğrenme (continuous learning) mekanizmalarını birleştirerek kaynak-doğrulamalı araştırma ve görev yürütme sağlayan uyarlanabilir ajan çatısı.

### [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)
- **Desteklenen Araçlar:** Python / Çoklu-Ajan Finansal Çerçeve
- **Açıklama:** Gerçek bir yatırım şirketini simüle eden (Temel Analist, Teknik Analist, Haber/Duyarlılık Analisti, Risk Yöneticisi ve Trader ajanları) açık kaynak finansal analiz ve piyasa simülasyonu framework'ü.

### [bytedance/deer-flow](https://github.com/bytedance/deer-flow)
- **Desteklenen Araçlar:** Python / LangGraph / MCP
- **Açıklama:** ByteDance tarafından açık kaynak olarak yayınlanan; web araması, kod yürütme sandbox'ı, alt-ajan koordinasyonu ve uzun rapor/podcast üretimi yapabilen derin araştırma (Deep Research) süper-ajan çatısı.

### [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)
- **Desteklenen Araçlar:** Python / Web UI / API
- **Açıklama:** Paralel planlama ve kaynak doğrulama ajanlarıyla yerel belgeler ve web üzerinde kapsamlı, atıflı (cited) araştırma raporları üreten otonom araştırma ajanı.

---

## 14. Ajan Değerlendirme, Gözlemlenebilirlik & Korumalar

Üretimdeki AI ajanlarının halüsinasyonlarını, gecikmesini, token maliyetini, araç çağırma isabetini ve güvenlik sınırlarını ölçen araçlar.

### [langfuse/langfuse](https://github.com/langfuse/langfuse)
- **Desteklenen Araçlar:** Python, TypeScript, OpenTelemetry, CrewAI/LangGraph/MCP
- **Açıklama:** Açık kaynak LLM ve ajan mühendisliği platformu. Çok adımlı ajan izleme (tracing), maliyet/gecikme analizi, prompt versiyonlama ve değerlendirme veri setleri sunar.

### [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)
- **Desteklenen Araçlar:** CLI / CI-CD
- **Açıklama:** Prompt, RAG ve ajan çıktılarını otomatik test eden; ayrıca **AI Red-Teaming** (prompt injection, jailbreak, veri sızıntısı) taramalarıyla güvenlik açığı yakalayan açık kaynak değerlendirme aracı.

### [confident-ai/deepeval](https://github.com/confident-ai/deepeval)
- **Desteklenen Araçlar:** Python (`pytest` uyumlu)
- **Açıklama:** LLM ve ajanlar için birim test (unit testing) çatısı. Araç çağırma doğruluğu, görev tamamlama, halüsinasyon ve RAG sadakati (faithfulness) gibi 14+ hazır metrik sunar.

### [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix)
- **Desteklenen Araçlar:** Python, OpenTelemetry
- **Açıklama:** Ajan adımlarını, gömme (embedding) kümelerini ve RAG geri çağırma kalitesini görsel olarak analiz eden açık kaynak gözlemlenebilirlik (observability) aracı.

### [NVIDIA/NeMo-Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)
- **Desteklenen Araçlar:** Python / Colang
- **Açıklama:** Ajanların konu dışına çıkmasını, tehlikeli araç çağrıları yapmasını veya yasaklı içerik/PII sızdırmasını önleyen programlanabilir güvenlik katmanı (guardrails).

---

## 15. Sesli, Görsel & Gerçek Zamanlı Ajanlar

Telefon görüşmesi, canlı müşteri desteği, toplantı asistanı veya video akışı gibi milisaniye gecikme gerektiren gerçek zamanlı multimodal ajan altyapıları.

### [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat)
- **Desteklenen Araçlar:** Python / WebRTC / WebSocket
- **Açıklama:** Ses tanıma (STT), LLM, ses sentezi (TTS), söz kesme (barge-in) ve görsel akışı düşük gecikmeli boru hatlarında birleştiren lider açık kaynak sesli & multimodal ajan framework'ü.

### [livekit/agents](https://github.com/livekit/agents)
- **Desteklenen Araçlar:** Python, Node.js / WebRTC
- **Açıklama:** LiveKit altyapısı üzerinde gerçek zamanlı sesli ve görüntülü AI ajanları (telefon/SIP entegrasyonu, çoklu konuşmacı, gerçek zamanlı araç çağırma) geliştirmeye yarayan açık kaynak SDK.
