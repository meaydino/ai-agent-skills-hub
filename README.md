# 🧠 AI Agent Skills Hub

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Agent Skills Standard](https://img.shields.io/badge/Standard-SKILL.md-6366f1?style=flat-square)](https://github.com/agentskills/agentskills)
[![MCP Compatible](https://img.shields.io/badge/Protocol-MCP-10b981?style=flat-square)](https://github.com/modelcontextprotocol/servers)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](https://makeapullrequest.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](https://opensource.org/licenses/MIT)

**AI Coding Agent ekosistemi (Antigravity, Claude Code, Cursor, Gemini CLI, OpenAI Codex, GitHub Copilot) için küratörlüğü yapılmış, kapsamlı ve üretim odaklı `SKILL.md`, kural (rules), workflow ve MCP sunucusu kataloğu.**

> Bu depo; açık kaynak topluluğundaki en popüler, aktif ve yüksek kaliteli AI coding agent yetenek paketlerini tek bir merkezde toplar, kategorize eder ve araç bazlı kurulum rehberleriyle sunar.

---

## 📑 İçindekiler

- [🎯 Neden AI Agent Skills Hub?](#-neden-ai-agent-skills-hub)
- [⭐ En Popüler Ana Repolar](#-en-popüler-ana-repolar)
- [🗂️ Kategori İndeksi](#️-kategori-i̇ndeksi)
- [🚀 Hızlı Başlangıç](#-hızlı-başlangıç)
- [🤝 Katkıda Bulunma](#-katkıda-bulunma)

---

## 🎯 Neden AI Agent Skills Hub?

Modern AI coding agent'ları artık yalnızca kod tamamlama araçları değil; planlama, test yazma, güvenlik denetimi, veritabanı migrasyonu ve tarayıcı otomasyonu yürüten otonom mühendislik yardımcılarıdır. Ancak bu yetenekler onlarca farklı GitHub reposuna, IDE kural formatına (`.cursorrules`, `.mdc`, `CLAUDE.md`, `GEMINI.md`, `AGENTS.md`, `SKILL.md`) ve MCP sunucusuna dağılmış durumdadır.

Bu hub:
1. **50+ doğrulanmış ve aktif açık kaynak repoyu** 9 temel mühendislik kategorisinde gruplar.
2. Her deponun **öne çıkan alt skill paketlerini** ve kullanım senaryolarını detaylandırır ([CATEGORIES.md](./CATEGORIES.md)).
3. **Antigravity, Claude Code, Cursor, Gemini CLI ve Codex** için proje bazlı ve global kurulum yollarını belgeler ([install-guide.md](./install-guide.md)).
4. **Bağlam kirliliğini (context bloat)** önlemek için minimal, proje odaklı skill seti oluşturma stratejileri sunar.

---

## ⭐ En Popüler Ana Repolar

| Repo | Yıldız | Desteklenen Araçlar | Temel Amaç |
| :--- | :---: | :--- | :--- |
| [obra/superpowers](https://github.com/obra/superpowers) | ~340k | Claude Code, Cursor, Codex, Antigravity | TDD, sistematik hata ayıklama, planlama ve doğrulama odaklı agent metodolojisi ve skill çerçevesi |
| [anthropics/skills](https://github.com/anthropics/skills) | ~213k | Claude Code, Antigravity, Codex, Çoklu Araç | Anthropic'in resmi `SKILL.md` koleksiyonu (belge işleme, `frontend-design`, `mcp-builder`, `skill-creator`) |
| [github/spec-kit](https://github.com/github/spec-kit) | ~156k | Copilot, Claude Code, Cursor, Gemini CLI | GitHub'ın resmi Spec-Driven Development (SDD) araç seti (`constitution`, `specify`, `plan`, `tasks`) |
| [garrytan/gstack](https://github.com/garrytan/gstack) | ~146k | Claude Code, Codex | Ürün planlama, mimari inceleme, tarayıcı QA ve dağıtım döngüsü için görüşlü (opinionated) mühendislik skill seti |
| [openai/codex](https://github.com/openai/codex) | ~140k | OpenAI Codex CLI | OpenAI'nin açık kaynak terminal coding agent'ı; `AGENTS.md` ve yerel `.agents/skills/` standardı |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | ~127k | Claude Code, Cursor, Gemini CLI, Antigravity | Üretim seviyesi web mühendisliği, performans ve yazılım kalitesi için çapraz uyumlu skill koleksiyonu |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | ~124k | Claude Code, Çoklu Agent | Oturum geçmişini sıkıştırıp sonraki oturumlara kalıcı bağlam (persistent memory) enjekte eden eklenti |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | ~110k | Gemini CLI | Google'ın açık kaynak terminal agent'ı; `GEMINI.md`, MCP ve uzantı/skill ekosistemi |
| [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) *(ayna: [worldflowai/everything-claude-code](https://github.com/worldflowai/everything-claude-code))* | ~100k+ | Claude Code, Antigravity, Cursor, Codex | Üretim seviyesi agent harness: skill'ler, alt-agent'lar, hook'lar, `strategic-compact` ve güvenlik kuralları |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | ~99k | Tüm MCP Destekli Agent'lar | Veritabanı, bulut, Slack, GitHub ve otomasyon için en geniş topluluk MCP sunucuları dizini |
| [666ghj/MiroFish](https://github.com/666ghj/MiroFish) | ~89k | Çoklu-Agent Simülasyon Motoru | Binlerce kalıcı hafızalı persona agent ile pazar tepkisi, ürün lansmanı ve kitle davranışı simülasyonu |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | ~85k | Claude Code, Codex, MCP | Çoklu-agent sürü (swarm) orkestrasyonu, yerel vektör/SQLite kalıcı hafıza (`AgentDB`) ve MCP platformu |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | ~82k | Claude Code, Antigravity, Codex | Kategorize edilmiş en popüler topluluk Claude & agent skill kürasyon listesi |
| [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | ~76k | Claude Code | İş akışları, özel komutlar, hook mimarisi ve alt-agent yönetimi için topluluk referans rehberi |
| [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | ~64k | Claude Code, Codex | Bağlam çürümesini (context rot) önlemek için izole alt-agent'larla çalışan spec-driven geliştirme sistemi |
| [sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills) | ~55k | Antigravity, Claude Code, Cursor, Gemini CLI | 900+ skill barındıran devasa koleksiyon ve tek komutla kurulum sağlayan `npx` CLI aracı |
| [wshobson/agents](https://github.com/wshobson/agents) | ~44k | Claude Code, Codex, Cursor, Copilot | Tek Markdown kaynağından birden fazla agent ortamına derlenen eklenti, skill ve subagent pazarı |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | ~42k | GitHub Copilot, Çoklu Agent | Resmi Copilot talimatları, prompt şablonları, chat modları ve `SKILL.md` koleksiyonu |
| [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | ~41k | Cursor IDE (`.cursorrules` / `.mdc`) | Dil ve framework bazlı en büyük Cursor kural dosyaları koleksiyonu |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | ~38k | Claude Code, Cursor, Codex, Antigravity | Resmi ekipler (Vercel, Supabase, Cloudflare vb.) ve topluluktan 1000+ çapraz uyumlu skill |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | ~37k | Tüm MCP Destekli Agent'lar | Erişilebilirlik ağacı (accessibility tree) üzerinden hızlı ve güvenilir tarayıcı otomasyonu & E2E test |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | ~36k+ | Claude Code | Claude Code için hook, slash command, workflow ve eklenti referans listesi |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | ~36k+ | Claude Code, Cursor, Gemini CLI, Codex | Çoklu agent rolleriyle çevik (Agile) yazılım mimarisi ve ürün geliştirme metodolojisi |
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | ~35k | Tüm MCP Destekli Agent'lar | GitHub'ın resmi MCP sunucusu: PR, Issue, Actions, güvenlik uyarıları ve kod arama |
| [steveyegge/beads](https://github.com/steveyegge/beads) | ~30k | Claude Code, Cursor, Codex, MCP | AI coding agent'lar için özel tasarlanmış, bağımlılık grafiği destekli görev takipçisi ve kalıcı hafıza sistemi |
| [eyaltoledano/claude-task-master](https://github.com/eyaltoledano/claude-task-master) | ~28k | Cursor, Claude Code, Windsurf, Roo | PRD belgelerinden görev ağacı çıkaran ve iteratif geliştirme takibi yapan görev yöneticisi |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | ~28k | Çapraz Platform Standardı | `SKILL.md` açık spesifikasyonu, doğrulama araçları ve referans şemaları |
| [yamadashy/repomix](https://github.com/yamadashy/repomix) | ~27k | Tüm LLM ve Coding Agent'lar | Kod tabanını tek bir AI-dostu, token-verimli pakete (XML/Markdown) dönüştüren CLI aracı |
| [coleam00/context-engineering-intro](https://github.com/coleam00/context-engineering-intro) | ~14k | Claude Code, Cursor, Çoklu Agent | Kodlama agent'ları için katmanlı bağlam mühendisliği (Context Engineering) başlangıç şablonu ve rehberi |
| [diet103/claude-code-infrastructure-showcase](https://github.com/diet103/claude-code-infrastructure-showcase) | ~10k | Claude Code | Hook'lar ile otomatik tetiklenen (auto-activating) skill mimarisi ve üretim altyapı örnekleri |
| [microsoft/TinyTroupe](https://github.com/microsoft/TinyTroupe) | ~7.8k | Python / LLM Persona Simülasyonu | Startup fikirleri, odak grupları (focus group), reklam metni ve ürün/UX akışları için çoklu-persona test motoru |

---

## 🗂️ Kategori İndeksi

Tüm repoların ayrıntılı açıklamaları ve öne çıkan alt skill paketleri için **[CATEGORIES.md](./CATEGORIES.md)** dosyasına göz atın:

1. **[Çekirdek Agent Skill Koleksiyonları](./CATEGORIES.md#1-çekirdek-agent-skill-koleksiyonları-multi-purpose--awesome-lists)** — Çok amaçlı ana depolar, açık standartlar ve awesome listeleri
2. **[Yazılım Mimarisi, Kod Kalitesi & TDD](./CATEGORIES.md#2-yazılım-mimarisi-kod-kalitesi--tdd-test-driven-development)** — Spec-Driven Development, TDD, sistematik hata ayıklama ve çevik metodolojiler
3. **[C/C++, Sistem Programlama & Bellek Güvenliği](./CATEGORIES.md#3-cc-sistem-programlama--bellek-güvenliği)** — RAII, `clang-tidy`, Valgrind, ASan/UBSan ve LSP tabanlı güvenli refaktöring
4. **[Full-Stack, Backend & DevOps](./CATEGORIES.md#4-full-stack-backend--devops)** — TypeScript, NestJS, Prisma, PostgreSQL, Supabase, Cloudflare, Stripe ve Docker
5. **[Frontend, UI/UX, Görsel & 3D](./CATEGORIES.md#5-frontend-uiux-görsel--3d)** — React, Next.js, Tailwind, shadcn/ui, Three.js, Excalidraw ve Mermaid diyagramları
6. **[Güvenlik & Kod Denetimi](./CATEGORIES.md#6-güvenlik--kod-denetimi)** — OWASP Top 10, SAST (Semgrep/CodeQL), secret scanning (Gitleaks) ve denetim skill'leri
7. **[Bağlam (Context), Hafıza (Memory) & Token Optimizasyonu](./CATEGORIES.md#7-bağlam-context-hafıza-memory--token-optimizasyonu)** — Continuous learning, `strategic-compact`, Memory Bank ve semantik erişim
8. **[Harici Araç & MCP Entegrasyonları](./CATEGORIES.md#8-harici-araç--mcp-entegrasyonları)** — GitHub, Playwright, Context7, veritabanları, Slack ve otomasyon sunucuları
9. **[Startup Ürün Doğrulama, Sentetik Kullanıcı & Çoklu-Persona Testi](./CATEGORIES.md#9-startup-ürün-doğrulama-sentetik-kullanıcı--çoklu-persona-testi)** — Odak grupları (focus groups), kitle simülasyonu ve sentetik kullanıcılarla UX/ürün testi

---

## 🚀 Hızlı Başlangıç

Farklı IDE ve CLI araçlarında (Antigravity, Claude Code, Cursor, Gemini CLI, Codex) proje bazlı ve global kurulum yolları, CLI örnekleri ve **bağlam kirliliğini (context bloat)** önleme stratejileri için **[install-guide.md](./install-guide.md)** rehberini okuyun.

Örnek tek satırlık CLI kurulumları:

```bash
# Antigravity & çoklu araç skill paketi kurulumu
npx antigravity-awesome-skills

# Vercel Labs açık Agent Skills paket yöneticisi ile tek bir skill ekleme
npx skills add anthropics/skills --skill frontend-design
npx skills add supabase/agent-skills
```

---

## 🤝 Katkıda Bulunma

Yeni bir açık kaynak skill reposu, kural seti veya MCP sunucusu önermek için:
1. Repoyu fork'layın ve yeni bir dal (branch) açın.
2. Önerdiğiniz deponun aktif olduğundan, açık lisanslı olduğundan ve gerçek bir mühendislik problemini çözdüğünden emin olun.
3. İlgili kategoriye ([`CATEGORIES.md`](./CATEGORIES.md)) kısa Türkçe açıklama ve öne çıkan skill listesiyle ekleme yapıp Pull Request gönderin.

---

<p align="center">
  <em>AI Coding Agent topluluğu için özenle derlenmiştir.</em>
</p>
