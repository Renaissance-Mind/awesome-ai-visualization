# Search Log

Last researched: 2026-12-18.

Publication follow-up on 2026-12-18: the live release check exposed that semantic-only ranking could omit SlidesWeaver even for its exact name. Added case-insensitive NFKC name promotion within the eligible filter set, invalidated the previous result-cache key and strengthened the real API acceptance checks for exact names, case/whitespace variants and excluded filters. This fixes lookup behavior without changing the source-backed catalog evidence.

This log records the discovery process used to seed the catalog. The goal is broad coverage with a clear audit trail, not a claim that every low-quality demo on GitHub has been included.

Update on 2026-12-18: added SlidesWeaver from official README, running guide, Conda environment, validation limits, root tree and GitHub metadata (6 stars, updated Nov 30, no declared license). Recorded JSON content/style input, Topology First/Text First schedules, native text versus selectable raster boundaries, Python 3.11/Node 22/CUDA/NVIDIA/local Z-Image-Turbo and APIMART live generation, system render/font dependencies, cloud privacy, PPTX/PDF/montage and degraded quality state. No candidate or mock pipeline was run. Official paper figures provide preview evidence; bundled input JSON was classified as instructions, not a generated artifact. Targeted direct scraper fetched the README HTTP 200; curated two official research images and running/environment/validation/appendix links. Broader paper/video/diagram/skills discovery mainly overlapped existing tools or required further verification. Catalog coverage is 911.

Update on 2026-12-16: added Code2LiveDeck after official README, package manifest, serving script, model card and current GitHub API verification (Apache-2.0, 16 stars). Recorded natural-language-to-interactive-HTML authoring with browser feedback, Python/Chromium/font/system requirements, compatible VLM/tool-calling endpoint, optional image API, remote/local privacy and model-generated command/trace boundaries. Model card four-GPU BF16 recipe is an example, not a fixed minimum; training data remains announced. No undocumented PPTX/PDF export claim. Initial scraper failed on stale local proxy; process-only NO_PROXY bypass fetched both official sources HTTP 200. Curated showcase/paper links, real research illustrations and setup/model/benchmark docs. Other discovery overlapped existing tools; web search transport failed, so research used official GitHub API and direct author sources. Coverage is 910. Candidate capabilities were source-verified, not runtime-tested.

Update on 2026-12-14: refreshed PaperBanana using current author README, requirements, GitHub metadata and original Google Research PaperVizAgent documentation. The current author repo is an evolving fork, so its identity/link are retained while the original implementation is explicitly linked. Documented Python 3.12, Gradio/Streamlit/CLI, Gemini or OpenRouter credentials (one sufficient), remote-provider privacy, hosted BYOK, dataset preparation and auto-retrieval fallback, concurrency and PNG/refinement paths. Removed the unsupported mandatory OCR dependency for method-text/caption inputs. Original PaperVizAgent has a separate demonstration-only disclaimer. Targeted scraping fetched two sources; retained actual figure previews, excluded avatars/badges and follow-up-project examples, and curated real demo plus configuration/dataset/requirements/original-code docs. Coverage remains 909. Candidate capabilities are source-backed, not a runtime test. Other discovery results were existing entries or require further verification.

Update on 2026-12-12: added Slide Sage after checking its official README, Agent Skill, security policy, Python requirements and current GitHub metadata (MIT, 4 stars). It converts technical material, metrics, PPTX/PDF and existing HTML into interactive HTML decks and local PDF exports. Recorded Python/Playwright/Chromium requirements, optional CDN/fonts, limited offline vendoring, readable notes/data in shared HTML and host-dependent model privacy. No native PPTX output claim. Two official pages were fetched successfully; kept gallery and three real deck examples, added workflow/security/dependency docs and excluded the branding banner from effect previews. Other discovery results overlapped existing tools. Catalog coverage is 909. Candidate capabilities are documentation-backed; the candidate was not executed.

Update on 2026-12-02. Added four projects and revised three existing records, bringing the catalog from 904 to 908 entries. Discovery combined GitHub searches for recently created diagram and presentation tools with a search for scientific figure generators.

- Sakana AI’s AutoIllustrate produces editable draw.io source and a separate restyled PNG. FigTree assembles editable SVG fragments from a paper or PDF. Its public repository has no license file. The paper contains examples of the generated figures. [AutoIllustrate pipeline](https://github.com/SakanaAI/AutoIllustrate/blob/main/docs/pipeline.md) · [FigTree implementation](https://github.com/yepengliu/FigTree) · [FigTree paper](https://arxiv.org/abs/2609.01006)
- open-diagram renders architecture maps from Python, JSON or a subset of Mermaid, with layout checks and optional Chromium PNG export. Oil Slide reconstructs approved artwork as HTML slides and PowerPoint with editable text. Checked the official diagram SVG and Oil Slide showcase image. [open-diagram gallery](https://open-diagram.dev/gallery.html) · [Oil Slide export guide](https://github.com/oil-oil/oil-slide/blob/main/oil-slide/references/restore-and-pptx.md)
- The former baoyu-design URL now resolves to Open Artifact. Updated the existing listing and checked its eight-slide First Light example and official demo recording. Paper2Any’s authors identify the Apache-2.0 repository as a legacy snapshot and Nexus Office as a separate hosted implementation. The Paper2Any examples now point to the original paper workflows. [Open Artifact examples](https://openartifact.net/playground/slides/) · [Paper2Any project status](https://github.com/OpenDCAI/Paper2Any#open-source-repository-vs-hosted-nexus-office)

- Azure Architecture Diagram Builder’s official demo now shows a maintenance notice. The maintainer plans to offer employee access first and gives no date for public access. GitHub’s API returns HTTP 403 with a repository block, and the previous README is unavailable. Replaced obsolete example and installation links with the service notice and the author’s description of the former tool. The monthly activity dataset records the blocked repository as unavailable. [Service status](https://aka.ms/diagram-builder) · [Author’s project description](https://techcommunity.microsoft.com/blog/azurearchitectureblog/beyond-the-canvas-the-azure-architecture-diagram-builder-becomes-agent-ready/4534590)

The targeted scrape retrieved ten official sources for the four additions, Open Artifact and Paper2Any. Their retained examples, documentation and media cover 46 distinct destinations. Checked repository files through GitHub, fetched linked pages, inspected preview image headers and verified section anchors. Capabilities and prerequisites come from the authors’ documentation. The model generation pipelines were not run.

Update on 2026-11-16: refreshed mcp_excalidraw using the current official README and GitHub API (MIT, 2,650 stars). Recorded CLI/REST access, 27 MCP tools, Node >=20, browser-only Mermaid/viewport operations, installed offline headless PNG/SVG rendering, optional embedded-scene PNGs, CJK/system-font requirements, CDN canvas fonts, encrypted optional sharing and private durable storage. Model privacy depends on the host. Targeted scraping fetched the README and homepage; preferred the current repository over the older homepage description, deduplicated demo links/assets and added official CLI/rendering/persistence/privacy sections. Coverage remains 904; other discovery results mainly repeated existing entries. Capabilities are documentation-backed, not a runtime test of the candidate.

Update on 2026-11-14: corrected Bang Motion's unsupported PPT output tag using the official README, starter HTML, exporter paths and GitHub metadata. The documented output is browser HTML with optional MP4; playback loads GSAP/fonts from CDNs, and export needs Node/Puppeteer/FFmpeg. Recorded optional image-generation and After Effects paths, provider privacy and network boundaries. Targeted scraping fetched the current README; retained twelve real style previews and curated the style gallery, authoring guide and exporter, excluding a generic YouTube channel from examples. Existing-entry coverage remains 904. An initial unchanged-live publication check passed before this catalog correction was identified.

Update on 2026-11-12: added PowerPoint Agent Skills by geekfujiwara after official README, safety guide, repository tree and GitHub metadata verification. Recorded the independent project's ten instruction-only Copilot in PowerPoint skills, Microsoft 365/organization/rollout and OneDrive dependencies, environment-dependent rendering, evidence checks and separately approved duplicate cleanup. Targeted scraping fetched the official README; retained its example section plus safety/theme/diagram guides, reclassifying a skill file from template to docs. Two direct attachment HEAD probes returned 403, so no unverified attachment assets were added. Catalog coverage is 904 entries.

Update on 2026-11-10: refreshed the existing GenOffice entry using its official README, detailed MCP/CLI sections and current GitHub API metadata. Added MCP as a tool form and recorded local stdio, visible in-app HTTP and optional network HTTP/file transfer, allowed roots and token configuration, installed-app/virtual-display requirements for headless rendering, cloud-provider calls and the limit of application-only hidden-content redaction. Recorded OOXML-copy behavior for ODF/legacy/Hancom imports. Targeted scraping fetched the official README; refreshed actual product/workflow previews and added CLI/MCP/privacy guides. Normalized a malformed legacy homepage-title dash to remove C1 controls exposed by Python YAML validation. Catalog coverage remains 903 entries.

Update on 2026-11-08: added Open Presentation Format (OPF) after official README, CLI manifest, quickstart, six-skill directory, MCP docs and GitHub API verification. Recorded local Node requirements, optional renderer/PPTX/font/converter packages, offline-after-setup operation, source formats and PowerPoint text-reflow/font limitations. Local MCP provides validation/catalog/text conversion rather than rendered PPTX export. Public pages currently differ on hosted-service availability and exact release pins, so this entry relies on verified local capabilities without asserting a hosted service or version set. Targeted scraping fetched two official sources; curated actual source-deck examples and moved package/template instructions into docs. Catalog coverage is 903 entries.

Update on 2026-11-06: refreshed stack-diagram after verifying new Google Cloud and Azure official icon-package support in the README and fetch_icons.py, new example paths in the repository tree, and current GitHub metadata. The existing Python/Playwright rendering and network/offline/privacy conditions still apply. Targeted scraping fetched the current official README and added the two cloud previews; prior example/workflow/geometry links were retained. Catalog coverage remains 902 entries.

Update on 2026-11-02: added stack-diagram after official README, skill requirements, repository tree and current GitHub API verification. Recorded tech-stack-to-architecture diagrams, inlined HTML/PNG/React outputs, Python 3.9+, Playwright/Chromium export, network-dependent icon fetching, offline viewing of completed artifacts, optional public-gallery posting, and separate code/font/logo licensing. Targeted scraping fetched the official README; retained five actual preview assets, one example section and two workflow/geometry documents. Catalog coverage is 902 entries. Upstream already contains this month's refreshed activity charts, which are preserved.

Update on 2026-10-31: added DataMagic from the official README, Agent Skill, recipe/voiceover workflows, cards package manifest and current GitHub metadata. Recorded table-to-animated-chart/video authoring, local Node/Remotion/headless-browser requirements, editable props/source and DVSpec workflows, optional remote/local narration, provider privacy and the experimental workbench boundary. Targeted scraping fetched the official README and recipe gallery. Curated six artifact previews, deduplicated paper/example links, and reclassified authoring instructions as docs; documented that recipe samples are replaced by the user's data. Catalog coverage is 901 entries.

Update on 2026-10-29: added video-use from Browser Use's official README, skill, transcription helper, product page and current GitHub metadata. Recorded raw-footage editing, cached word-level transcripts, local FFmpeg rendering, MP4/SRT/EDL outputs, optional overlay runtimes, ElevenLabs credentials/network requirements and audio/provider privacy boundaries. The documented hosted version remains a waitlist. Targeted scraping fetched two official sources; curated one official demo link, one deduplicated workflow preview and two project guides, removing waitlist/brand links and API-key settings from example surfaces. Catalog coverage is 900 entries.

Update on 2026-10-27: added GitHub Repository Statistics Infographic Skill from the official github/gh-aw skill, requirements manifest, directory listings and GitHub API metadata. It renders supplied summaries/cached PR data into an eight-panel PNG, with separate source auditing. Recorded Python/Pillow/font requirements, network-free script operation, optional complete Git history and account-attribution limitations. Its bundled example is explicitly synthetic and only demonstrates the input schema; this refresh generated no mock repository statistics. Targeted scraping fetched the official skill successfully and retained its schema example plus data-contract reference. Catalog coverage is 899 entries.

Update on 2026-10-25: added OpenFlowKit from its official README, product/changelog pages, CLI/FAQ documentation and current GitHub metadata. Recorded agent canvas editing, diagram-code imports, repository maps with file:line evidence, static/animated exports, Node and WebGL requirements, self-hosting and offline boundaries, optional provider/local-model configuration, browser storage and external data flows. Targeted scraping fetched two official sources. Curated one real repository-map route, eleven artifact previews and five docs links; excluded duplicate root-app links, homepage poster and feature marketing pages from example surfaces. Catalog coverage is 898 entries.

Update on 2026-10-23: added Whimsical Official Remote MCP after official README, product page, repository tree and GitHub metadata verification. Kept it distinct from the existing community server. Recorded hosted Streamable HTTP, OAuth/PKCE, account/network requirements, workspace data handling, editable board/doc outputs, PNG snapshots and remote write/comment capabilities. The MIT repository is an integration guide, not hosted server source. Targeted scraping fetched two official sources; retained seven actual artifact screenshots, four project guides and one template index, excluding the commented-out demo GIF, creator promotion, generic client docs and brand images. Catalog coverage is 897 entries.

Update on 2026-10-21: refreshed the existing K-Dense scientific-agent-skills entry using the current official README, scientific-visualization instructions, repository tree and GitHub API metadata. Recorded Python 3.11+/uv requirements for pinned examples, network-free bundled CLIs, optional plotting/document libraries, Chrome/Chromium for Kaleido static export, source-data integrity checks and the limits of automated validation. Collection-wide API, privacy and GPU needs remain workflow-specific. Targeted scraping fetched the official README; added two visualization documents and one Matplotlib example reference, and removed a generic channel from examples. Entry count remains 896.

Update on 2026-10-19: added Axiom Visualization Skills from the official README, building-dashboards and metrics-chart instructions, repository tree and current GitHub metadata. Recorded intent/log/metrics and dashboard-migration inputs, remote Axiom dashboard deployment with separately configured API credentials or MCP OAuth, local Python plotting of saved JSON, optional gnuplot exports, and remote-write/privacy implications. Targeted scraping fetched the official README; curated two dashboard templates and the official MCP setup guide, excluding generic agent-platform submission documentation. Catalog coverage is 896 entries.

Update on 2026-10-17: refreshed the existing presentation-skill entry from its v0.9 release link to official v0.14.0. Verified the current README, release API, MIT license and GitHub metadata. Recorded local Python/Node requirements, optional LibreOffice/Poppler render verification, native method and scientific-figure layouts, source-retention checks, and hash-bound review receipts. Official studies are explicitly synthetic nonclinical examples rather than research evidence. Targeted scraping fetched both official sources; removed generic GitHub docs, promotion material, feedback templates, and duplicate preview links. Entry count remains 895.

Update on 2026-10-15: added Arch Diagram Skill by Guangke after checking its official README, SKILL workflow, template/example references, MIT license, and current GitHub metadata. It converts architecture requirements into editable standalone SVG with semantic palettes and accessible metadata. Local SVG viewing is distinguished from host-agent authoring; no separate API, GPU, or hosted backend requirement is documented. Targeted scraping fetched the README successfully; curated research adds four official SVG examples/templates and two workflow/export documents. This pass completes the candidate deferred by the earlier Cloudflare authorization failure.

Update on 2026-10-13: accepted community PR #4 for OrkasVideoStudio after reconciling its catalog addition with current main. Verified official README and MIT license, refreshed the entry description and star snapshot, added official workflow documentation and prompt examples, and synchronized all eight README catalogs and generated frontend data. The linked video demonstration returned HTTP 404 and was excluded. Research was limited to this newly accepted entry.

Update on 2026-10-13: accepted community PR #3 for Orkas after reconciling its catalog addition with current main. Verified official README and MIT license, refreshed the entry description and star snapshot, added official workflow documentation and demo evidence, and synchronized all eight README catalogs and generated frontend data. Research was limited to this newly accepted entry.

Update on 2026-10-11: added slides by kju4q and khan-explainer using official GitHub READMEs, repository trees, and current API metadata. The former reproduces repository results for offline HTML explainers; the latter uses measured narration for board-drawing videos, tutorials, and clips. Local execution, macOS requirements, optional APIs, and optional neural speech/transcription dependencies are described explicitly. Targeted scraping fetched both official sources successfully; curated research retains three template/tutorial/scene examples, one board preview, and two skill workflow documents.

Update on 2026-10-09: added Marp Presentation Skill by DavidElsdoerfer, Circuit Diagram Skill, and GeoGebra Skills by luzwales after official GitHub README, metadata, and rendering-code verification. These cover brand-aware Markdown presentations, deterministic DC-circuit diagrams and worked solutions, and editable geometry projects. GeoGebra rendering explicitly requires the official online runtime. Targeted scraping fetched three official sources successfully, retaining three circuit preview assets and three Marp documentation links. Repository licensing uncertainty for GeoGebra is recorded rather than inferred from its README statement.

Update on 2026-10-07: refreshed source-backed dynamic web decks, AI-assisted live-classroom presentations, standard-library editable slide export, verified animated SVG production, pull-request code maps, zero-daemon mind maps, source security assessment reports, and bilingual product launch videos from official GitHub repositories, project pages, README evidence, live web/GitHub searches, and current GitHub metadata. This pass added DynamicDecks Skill, OpenRoom, open-slide-py, SVG Animator Skill, Code Guide, mindmap-skills, Security Scan Skill, and Demo Video Creator Skill. The targeted scraper ran only against these eight records, fetched ten official sources successfully with no failed fetches, and kept fifteen official examples, twenty-one artifact preview assets, and twenty-six project-relevant docs links after removing generic platform documentation, an authentication endpoint, a donation image, and a localization page from artifact surfaces. One malformed OpenRoom homepage apostrophe was normalized before merge so no C1 control character entered the research cache.

Update on 2026-10-03: refreshed source-backed interactive workflow diagrams, research-focused editable PowerPoint skills, offline HTML presentation players, typed slide editors with MCP control, self-checking codebase reports, transcript-to-study-pack workflows, agent-built explainer and promo videos, and general course-video production from official GitHub repositories, project pages, README evidence, live web/GitHub searches, and current GitHub metadata. This pass added Interactive Workflow Skill, PPT Art Director, Cue Presentation Framework, deckforge by lrivallain, Code Flow Report, Transcript per Slide, Video Kit by WorthingtonCloud, and Tutorial Video Skill. The targeted scraper ran only against these eight records, fetched nine official sources successfully with no failed fetches, and kept thirty-four official examples, thirteen artifact preview assets, and forty-three project-relevant docs links after removing cross-project source repositories, generic platform documentation, duplicate homepage media, brand-only images, and configuration files from example surfaces. An early Visio MCP candidate was excluded because its repository currently contains a design and contract probes rather than the advertised editable diagram application.

Update on 2026-10-01: refreshed source-backed local presentation workspaces, multi-format document and deck skills, PPTX design reverse engineering, exact-text SVG infographic generation, motion-reference catalogs, research-to-explainer-film workflows, offline narrated video generation, and agent-skill evaluation dashboards from official GitHub repositories, project pages, README evidence, live web/GitHub searches, and current GitHub metadata. This pass added Cicero's Hoard, Doc and Deck Skills, PPT Skills by xu-jin-cs, SVG Infographic Skill, Awesome AI Motion, Voice Film Skill, Explainer Video Skill by rohithgoud30, and skillbench by fielding. The targeted scraper ran only against these eight records, fetched nine official sources successfully with no failed fetches, and kept twenty-nine official examples, twenty-eight artifact preview assets, and twenty-one project-relevant docs links after removing cross-project credits, dependency documentation, and a third-party notice from example surfaces and reclassifying workflow specifications as docs.

Update on 2026-09-29: refreshed source-backed hosted PowerPoint MCP generation, SAP-aware draw.io architecture diagrams, offline HTML presentation skills, evidence-traceable research decks, PDF/web-to-mind-map conversion, reproducible data-report dashboards, and animated Manim presentations from official GitHub repositories, project pages, README evidence, live web/GitHub searches, and current GitHub metadata. This pass added Plus AI MCP, ARC-DRAW, html-slides by 32Lwk, Consulting HTML PPT Skill, Research2Slides, mindlm-mcp, Report Agent by Ivan2330, and Manim Slide Decks Skill. The targeted scraper ran only against these eight records, fetched eleven official sources successfully with no failed fetches, and kept fifty-six official examples, twenty-seven artifact preview assets, and twenty-one project-relevant docs links after removing a placeholder mind-map GIF, a generic environment-example link, generic Claude documentation, a sales-contact link, a generic video channel, and brand-only Plus AI media.

Update on 2026-09-27: refreshed source-backed cross-harness deck skills, Windows PowerPoint COM/MCP guidance, professional PPTX generation workflows, HTML presentation skills, editable PowerPoint deck engines, ECharts MCP Apps rendering, and visualization-router skills from official GitHub repositories, nested SKILL files, product/homepage evidence, live web/GitHub searches, and current GitHub metadata. This pass added slides by jameshemson, ClaudePowerPointSkill, DERA Presentation Skill, UI UX Pro Max Slides Skill, xxc-pptx-gen, pptx-gen by alfonsograziano, echart-mcp-view, and Visualize Skill by melodic-software. The targeted scraper ran only against these eight records, fetched nine official sources successfully with one non-blocking npm package-page 403, and kept five official examples, two artifact preview assets, and one project-relevant docs link after scrubbing generic Claude platform docs and a brand-only share image.

Update on 2026-09-26: refreshed source-backed presentation skills that help agents turn briefs, PDFs, Office files, data, and technical text into HTML decks and exportable presentation artifacts from official GitHub repositories, README evidence, project homepages, live web/GitHub searches, and current GitHub metadata. This pass added slides-skill by korbinjoe, ppt-skill by cookaihq, and AgentBuff Presentation Skills. The targeted scraper was run against only these three records, but local HTTPS requests to raw GitHub and the project homepages failed with LibreSSL EOF errors, so the merged research records keep browser-verified official page evidence and manually curated official docs/examples; a very sparse overlapping PPTX MCP candidate was rejected as low-signal duplication.

Update on 2026-09-25: refreshed source-backed Excalidraw diagram generation, semantic diagram editing, local diagram rendering, diagram animation, PowerPoint MCP design-system tooling, and skill-evaluation dashboard support from official GitHub repositories, README evidence, product/homepage evidence, live web/GitHub searches, and current GitHub metadata. This pass added excalidrawer, Excalidraw Architect MCP, Excalimate, drawmode, excalidraw-render, excalidraw-mcp by dtour, Chuk MCP PowerPoint Server, and skill-evaluator. The targeted scraper ran only against these eight records, fetched ten official sources successfully with no failed fetches, and kept six official examples, sixteen preview assets, and twenty-nine docs links after scrubbing one generic Excalimate Open Graph image.

Update on 2026-09-24: refreshed source-backed portable HTML deck skills, video-to-PowerPoint workflows, deterministic PowerPoint agent tooling, content-to-HTML report skills, strategy and competitor-research report skills, brand visual-research reports, and creator analytics dashboards from official GitHub repositories, README evidence, product/homepage evidence, live web/GitHub searches, and current GitHub metadata. This pass added Presentation Forge, video2ppt, ppt-skill by Brusdeylins, web-content-designer, strategy-skill, Visual Research, GapHunter Skill, and creator-analytics. The targeted scraper ran only against these eight records, fetched ten official sources successfully with no failed fetches, and kept twelve official examples, twelve preview assets, and seven docs links with no signed asset URLs or dummy media introduced.

Update on 2026-09-23: refreshed source-backed image-generation skills, corroborated customer-research report skills, Mermaid validation/rendering support, native PPTX automation, HTML-to-PPTX conversion, local diagram/dashboard/infographic MCP tooling, and prompt-driven canvas diagramming from official GitHub repositories, README evidence, homepage evidence, live GitHub searches, and current GitHub metadata. This pass added nano-banana-pro, skill-generate, Voice of Customer Skills, MCP Mermaid Validator, pptx-mcp-server by knorq-ai, html2pptx-mcp, VizCharter, and SketchFlow. The targeted scraper ran only against these eight records, fetched nine official sources successfully with no failed fetches, and kept four official docs links after excluding one non-artifact Substack image from the VoC research record.

Update on 2026-09-22: refreshed source-backed local media editing MCPs, hosted AI video-production connectors, molecular and genetic-variant visual dashboards, source-proof report skills, verified SVG branding skills, self-hosted knowledge graph workspaces, and token-usage dashboards from official GitHub repositories, product pages, README evidence, live GitHub searches, and current GitHub metadata. This pass added postward-creative-mcp, MaxVideoAI Plugin, pymol-visualize-skill, AlphaGenome Variant Visualization Skill, show-me, krrish-skills, prax, and TokenPulse. The targeted scraper ran only against these eight records, fetched twelve official sources successfully with no failed fetches, and kept twenty-four official examples, twenty-three preview assets, and forty-nine docs links; a dead Substack homepage for show-me was excluded so only live official repository evidence remained.

Update on 2026-09-20: refreshed source-backed office runtimes, academic slide-generation benchmarks, reinforcement-learning slide environments, structured PPTX editing research, live meeting presentation agents, PowerPoint automation examples, shared slide workspaces, and preflight HTML deck skills from official GitHub repositories, project docs, arXiv papers, product pages, README evidence, live web/GitHub searches, and current GitHub metadata. This pass added Univer, DECKBench, SlideForge RL, SLIDEFORGE, DeckVoice, Aspose.Slides Agentic .NET Examples, Slidra, and Preflight Decks. The targeted scraper ran only against these eight records, fetched fourteen official sources successfully with no failed fetches, and kept sixty-two official examples, thirty preview assets, and thirty-five docs links after scrubbing one credential-example path from SLIDEFORGE.

Update on 2026-09-19: refreshed agent-native slide editors, visual-production skill packs, comic/carousel infographic skills, paper-to-talk workflows, narrated demo-video skills, and text-source architecture diagram systems from official GitHub repositories, project homepages, README/SKILL evidence, live GitHub searches, and current GitHub metadata. This pass added Turboslide, Design Buddy, text-to-comic, ig-carousel-skill, paper-to-podium, claude-video-generator, Markdy, and zumen. The targeted scraper ran only against these eight records, fetched twelve official sources successfully with no failed fetches, and kept seven official examples, two artifact preview assets, and thirty docs links after scrubbing generic Clawhub ecosystem banners, brand-only screenshots, mascot/homepage art, and dependency-only links.

Update on 2026-09-18: refreshed source-backed HTML deck, structured infographic, audited AWS architecture diagram, and branch-review visualization tooling from official GitHub repositories, README evidence, live GitHub searches, and current GitHub metadata. This pass added html-deck, fp-infographic-agent-kit, aws-architecture-diagram, and human-review. Narrative-only presentation-planning and weak search-only infographic candidates were rejected because they did not produce a rendered visual artifact or had insufficient official artifact evidence.

Update on 2026-09-16: refreshed local AI Office editing, Power BI and Fabric agent skills, compact HTML report DSLs, deterministic chart/dashboard rendering, browser-motion video skills, offline HTML deck skills, Beamer thesis-defense slide generation, and image-to-editable-PPTX reconstruction from official GitHub repositories, project homepages, README evidence, live GitHub searches, and current GitHub metadata. This pass added GenOffice, Power BI Agentic Development, minidoc, SlickFast, Bang Motion, skills-slides, Beamer Academic, and img2ppt-lite. The targeted scraper ran only against these eight records, fetched thirteen official sources successfully with no failed fetches, and kept thirty official examples, sixty preview assets, and nine docs links.

Update on 2026-09-15: refreshed concept-modeling skills, PDF-to-knowledge graph MCP tooling, paper-to-seminar deck conversion, local codebase ontology maps, Chartbrew dashboard MCP access, and PDF-to-editable-Word preprocessing from official GitHub repositories, project homepages, README evidence, live GitHub searches, and current GitHub metadata. This pass added concept-skills, DocuGraph MCP, Paper2Seminar, Ontology Atlas, chartbrew-mcp, and pdf-to-editable-word-skill. The targeted scraper ran only against these six records, fetched eight official sources successfully with one non-blocking skills.sh mirror 404, and kept three official examples, six artifact preview assets, and thirty-five docs links after removing brand-only Ontology Atlas media.

Update on 2026-09-13: refreshed reviewed slide-image MCP workflows, agent status dashboards, reliability engineering trace/report dashboards, PowerPoint MCP skill layers, structured audit-report visualizers, Kiro PowerPoint workflows, self-hosted n8n/MCP presentation generation, Markdown-to-Canva slide layout pipelines, code-health report skills, and spreadsheet-to-Claude-Design dashboards from official GitHub repositories, README/SKILL evidence, project homepages, live GitHub searches, and GitHub metadata. This pass added Decksmith, Agent Dashboard, Agent Reliability Lab, PowerPoint Generator Skill, Findings Visualizer, PowerPoint Design Power, AI Presentation Generator by Amit, canva-slide-layouts, Tenet Skills, and dashboard-canvas. The targeted scraper ran only against these ten new records, fetched twelve official sources successfully with no failed fetches, and kept two official examples, seventeen preview assets, and five docs links after scrubbing generic platform setup docs, API-key signup links, and non-artifact branding media.

Update on 2026-09-12: refreshed presentation-planning skills, Chinese hand-drawn infographic generation, Kroki-backed diagram rendering, DevOps Mermaid generators, agent-pushed architecture maps, executive-dashboard HTML skills, Power BI PBIP visual-authoring toolkits, Claude Code usage dashboards, VChart data dashboards, and Kubernetes topology documentation from official GitHub repositories, README/SKILL evidence, live GitHub searches, PyPI metadata, and GitHub metadata. This pass added Presentation by eruto-skills, Create Hand-drawn AI Infographic, diagram-studio-mcp, DevOps Flow Viz MCP, AgenticMap, CN Exec Dashboard Skill, PBI Claude Toolkit, claude-prospector, Vizboard, and Kubedian. The targeted scraper ran only against these ten new records, fetched eleven official sources successfully with no failed fetches, and kept one official example, two preview assets, and five docs links after scrubbing two generic platform documentation links.

Update on 2026-09-11: refreshed source-backed git-work reporting, HTML-to-PPT export, JSON-to-editable-PPTX rendering, Claude Code session dashboards, declarative agent-authored dashboard panels, RTL Arabic infographic generation, affiliate-content visual pipelines, data-communication skills, and official LightningChart JS MCP guidance from official GitHub repositories, project homepages, README/SKILL evidence, live web/GitHub searches, and GitHub metadata. This pass added Git Work Report, HTML to PPT Deck Export, slides-skill by Rich627, LunaCore HUD, DataGrout Smart Panels, Arabic Editorial Infographic, affiliate-skills, DataInk, and LightningChart JS MCP Server. The targeted scraper ran only against these nine new records, fetched eleven official sources successfully with no failures, and kept fourteen official examples, sixteen preview assets, and twenty docs links after scrubbing one non-artifact marketing image plus generic/dependency documentation links.

Update on 2026-09-10: refreshed browser sketch-to-agent-prompt tooling, AI visibility reporting, local WeChat intelligence reports, holographic card and 3D scene skills, verified FFmpeg/video-agent tooling, hand-drawn style prompt galleries, consulting-grade HTML/PDF deck generation, editorial poster generation, image-story video workflows, and local Codex skill dashboards from official GitHub repositories, product pages, README/SKILL evidence, live web/GitHub searches, and GitHub metadata. This pass added M3E Canvas, NiubiGEO, WeChat Intelligence Hub, Holo Card Studio, ffmpeg-skill, handraw-style, dream-loop, consulting-pptx-skill, Yingzao, Image Story Video Wizard, and Codex Skill Stats & Dashboard. The targeted scraper ran only against these eleven new records, fetched fourteen official sources successfully with one npm package-page 403 response, and kept seven official examples, twenty-two preview assets, and twenty-three docs links after scrubbing one generic Anthropic Agent Skill documentation link.

Update on 2026-09-09: refreshed editable and image-first PowerPoint skills, Codex-only visual deck generation, portrait-first HTML slide skills, AntV/Graphviz infographic routing, open deck-spec production contracts, Chinese-first PptxGenJS guidance, and Instructional Agents course/slide conversion from official GitHub repositories, project homepages, README/SKILL evidence, live web/GitHub searches, and GitHub metadata. This pass added open-kimi-ppt-skill, Infographic Creator for Codex, Show Anywhere Slide, Codex PPT by qybaihe, PPT Design Skill, SlideCraft by wellkilo, huashu-slide-codex, deck.md, Instructional Agents Skills, pptx-cn, and cjl-slides. The targeted scraper ran only against these eleven new records, fetched thirteen official sources successfully with no failed fetches, and kept thirty-three official examples, thirty-five preview assets, and eighteen docs links after removing one generic arXiv root link and adding sparse official docs links for SlideCraft, huashu-slide-codex, cjl-slides, and pptx-cn.

Update on 2026-09-08: refreshed agent-native HTML deck generation, editable HTML-to-PPTX conversion, Slidev presentation skills, Treasure Data dashboard/report skills, live PowerPoint MCP editing, DeepSeek Harness and 2slides presentation generation, spec-driven presentation MCP workflows, architecture-diagram DSL rendering, codebase mind-map generation, editorial diagram skills, and story-first PPT production from official GitHub repositories, project homepages, live web/GitHub searches, and GitHub metadata. This pass added keynot, html-to-editable-pptx, CF DevTools, TD Skills, PowerPoint MCP by kzarzycki, dsh-ppt, Spec-Driven Presentation Maker, 2slides Skills, Squinch, codebase-mindmap, Diagram Design, and Knowledge Cat PPT Skill. The targeted scraper ran only against these twelve new records, fetched sixteen official sources successfully with no failed fetches, and kept twenty-nine official examples, thirty-three preview assets, and thirty-one docs links after scrubbing a generic Claude Code docs link, a CloudFormation launch-button asset, and generic Squinch OG/mascot images.

Update on 2026-09-07: refreshed academic PPT and poster skills, PowerPoint speaker-note extraction, Office and Illustrator agent-control utilities, WorkBuddy slide/PPTX skills, data-to-dashboard research, interactive-dashboard QA evaluation, and Power BI visualization-guidance agents from official GitHub repositories, README evidence, arXiv paper pages, live web/GitHub searches, and GitHub metadata. This pass added Harness Anything, speaker, scholar-ppt-cn, paper-analyst, Paper Figure PPTX Skill, Academic Poster Generator Skill, WorkBuddy Skills, Data-to-Dashboard, DashboardQA, and Power BI Visualization Expert Mode. The targeted scraper ran only against these ten new records, fetched thirteen official sources successfully with no failed fetches, and kept twenty-one official examples, five preview assets, and five docs links after scrubbing generic arXiv platform docs, funder images, and a generic social image.

Update on 2026-09-06: refreshed HTML artifact skills, Tufte-style chart-generation guidance, static-HTML dashboard restyling, pyecharts skill workflows, cross-IDE data-analysis dashboards, Codex tldraw/code-graph diagramming, adversarial review dashboards, eval benchmark dashboards, and architecture-diagram validation agents from official GitHub repositories, README evidence, project homepages, live web/GitHub searches, and GitHub metadata. This pass added html-it, tufte-data-viz, html-viz, Pyecharts Skills, CrushData AI, codex-tldraw-mcp, Agent Review Panel, eval-layer, and diag-agent. The targeted scraper ran only against these nine new records, fetched twelve official sources successfully with two npm package-page 403 responses, and kept two official examples, nineteen preview assets, and ten docs links after scrubbing generic Claude platform docs and one non-project AWS Open Graph image.

Update on 2026-09-05: refreshed local and MCP-based mind-map renderers, XMind-specific agent workflows, NotebookLM/Gemini Notebook artifact automation, data-to-dashboard/report agents, and Canva report-deck skills from official GitHub repositories, README evidence, project homepages, live web/GitHub searches, and GitHub metadata. This pass added Crewlyze, YMind, NotebookLM MCP Server, XMind Ultimate MCP Server, Mind Map MCP Server by sawyer-shi, AI Data Analyst, and canva-monthly-report. The targeted scraper ran only against these seven new records, fetched nine official sources successfully with two npm package-page 403 responses, and kept sixteen official preview assets plus four docs links after scrubbing one non-artifact Crewlyze branding image.

Update on 2026-09-04: refreshed agent-native PowerPoint toolkits, hosted presentation-outline MCP workflows, self-contained HTML deck skills, source-cited repository diagramming, cloud architecture SVG generation, diagram-rendering MCP utilities, transit-map process diagrams, and verifiable data-science report/dashboard agents from official GitHub repositories, project homepages, README evidence, live GitHub searches, and GitHub metadata. This pass added PPT Agent Kit, OutSlide MCP, decklet, Mirofy, ArchLex, Diagrammo MCP, metro-map-tool, and Data Science Agent. The targeted scraper ran only against these eight new records, fetched fourteen official sources successfully with no failed fetches, and kept forty-two official examples, nineteen official preview assets, and twenty-five docs links after scrubbing tracking parameters, oversized encoded Diagrammo share URLs, loader/marketing images, and duplicate already-cataloged candidates.

Update on 2026-09-03: refreshed live and native PowerPoint MCP tooling, self-hosted presentation platforms, Keynote/PDF slide harvesting, Markdown-native collaborative docs/slides/sheets skills, browser-based Marp authoring, and data-to-PowerPoint reporting workflows from official GitHub repositories, product pages, README evidence, live web/GitHub searches, and GitHub metadata. This pass added Deckary PowerPoint MCP, KitchenSink4PPT, Pacific Data Hub Agent MCP, pptlive, Deckyard, Keynote Harvest MCP, DotMD Skills, and HTML Slide Studio. The targeted scraper ran only against these eight new records, fetched fourteen official sources successfully with no failed fetches, and kept eight official examples, five official preview assets, and twenty-eight docs links after scrubbing generic platform documentation, a dependency-doc link, a Calendly marketing link, and button-like or non-project assets.

Update on 2026-09-02: refreshed Markdown-to-Keynote/PPTX deck compilers, intent-audited presentation skill packs, technical-solution deck skills, paper-to-academic-talk workflows, typed architecture diagram MCP tooling, local browser-based artifact editing, coding-agent activity maps, and Polars-backed AI dashboard libraries from official GitHub repositories, project pages, live web/GitHub searches, and GitHub metadata. This pass added whitedeck, Presentation Delivery Skills, techdeck, Academic Presentation Skill, Dia-GramV, EditItAll MCP, agenttrail, and FlexViz. The targeted scraper ran only against these eight new records, fetched ten official sources successfully with no failed fetches, and kept nine official examples, twenty-three official preview assets, and seven docs links with no presigned URLs, placeholders, or credential-like links introduced.

Update on 2026-09-01: refreshed paper-to-slide research agents, dynamic slide-update benchmarks, portable deck-authoring skills, narrated HTML presentation kits, generative UI guidance MCP tooling, deterministic diagram rendering, hosted whiteboard/IdeaBoard MCP workflows, and local codebase architecture viewers from official GitHub repositories, project pages, live web/GitHub searches, and GitHub metadata. This pass added Auto-Slides, SlideAgent, PPTWork, OpenDeck, Generative UI MCP, straightedge, MockFlow IdeaBoard MCP, and arch-viewer. The targeted scraper ran only against these eight new records, fetched eleven official sources successfully with one npm package-page 403, and kept twenty-eight official examples, thirty-nine official preview assets, and nine docs links after scrubbing a generic project-page template, dependency/vendor docs, broad MockFlow wireframe links, and non-IdeaBoard marketing media.

Update on 2026-08-31: refreshed editable HTML-deck, hosted visual-design plugin, Typst slide skill, MDX slide-authoring, data-driven reporting, Tableau dashboard skill, LLM/agent error-analysis dashboard, and local token/cost dashboard surfaces from official GitHub repositories, README evidence, project homepages, live GitHub searches, and GitHub metadata. This pass added Anchor Deck, StarryKit Plugin, SeaSlides, Amaroad, SlideFlow, Tableau Dashboard Creator Skill, CLEAR, and Tokdash. The targeted scraper ran only against these eight new records, fetched fourteen official sources successfully with no failed fetches, and kept eight official examples, forty official effect assets, and twenty-two docs links after scrubbing generic vendor docs, brand-pill icons, a generic photo, and off-scope Tylina/Typst showcase assets.

Update on 2026-08-30: refreshed content-to-visual skill packs, certified BI/dashboard skills, plain-file course publishing, local agent execution graphs, biomedical literature graph discovery, web-page extraction, and AI-agent trace debugging surfaces from official GitHub repositories, README evidence, project homepages, live GitHub searches, and GitHub metadata. This pass added viz-pack, Claude BI Skills, Coursewright, Loopy, Noodle Biomedical Literature Discovery MCP, lightbrowse, Agent Tools Playground, and Agent Trace Viewer. The targeted scraper ran only against these eight new records, fetched eleven official sources successfully with no failed fetches, and kept twenty-two official examples, four artifact preview assets, and five docs links after scrubbing non-artifact mascot/Open Graph media and governance-only links.

Update on 2026-08-29: refreshed editable scientific-figure reconstruction, local AI office-suite, open-source AI video editing, cinematic product-video skills, local co-writing visual canvas, scroll-driven website skills, drama storyboard/prompt pipelines, and local-first science-report/figure workbench surfaces from official GitHub repositories, README evidence, project homepages, live GitHub searches, and GitHub metadata. This pass added Scientific Illustrator, HermesOffice, Pireel Studio, video-shotcraft, Cowrite, scroll-craft, drama-skills, and Open Science Desktop; it also refreshed Codex Slides GitHub metadata after the existing row showed a newer official star/update state. The targeted scraper ran only against these eight new records, fetched eleven official sources successfully with no failed fetches, and kept twenty-five official examples, twenty-six official preview assets, and thirteen docs links; a duplicate Codex Slides candidate and a thin Meshery MCP Server candidate were rejected before merging.

Update on 2026-08-28: refreshed agent-facing infographic, semantic-icon, timeline, visual-card, research-grounded visual-generation, and codebase-to-infographic/video surfaces from official GitHub repositories, README evidence, AntV/Napkin product documentation, PyPI metadata, live web/GitHub searches, and GitHub metadata. This pass added Napkin AI MCP Server, Infographic MCP Server by byebyebruce, mcp-icon, Timeline Generator MCP, figurify-mcp, Vibe Deck MCP, Arcanea InfoGenius, and VibeGraphics. The targeted scraper ran only against these eight new records, fetched eleven official sources successfully with no failed fetches, and kept five official examples, seventeen preview assets, and thirteen docs links after scrubbing generic API-key, docs.github.com, Slack app, environment-file, and non-project parent-page links.

Update on 2026-08-27: refreshed document-conversion, Google Workspace artifact-control, AI-native video-production, local decision-dashboard, PowerPoint add-in/MCP, Xmind mind-map, and Claude Code usage-dashboard surfaces from official GitHub repositories, README evidence, project documentation/homepages, live web/GitHub searches, and GitHub metadata. This pass added all2md, Google Workspace MCP Server, claude-code-video-toolkit, local-dashboard-builder, PPT-KIT, Xmind Generator MCP Server, Token Dashboard, and Claude Usage Dashboard. The targeted scraper ran only against these eight new records, fetched eleven official sources successfully with no failed fetches, and kept thirty-five official examples, twenty-one official preview assets, and forty-eight docs links after stripping tracking parameters and removing one non-project newsletter asset.

Update on 2026-08-26: refreshed codebase explainer, in-chat Chart.js dashboard, Windows PowerPoint COM automation, offline markmap, browser mind-map editor, Mermaid-to-architecture-image, JavaScript PowerPoint, and Claude Skill canvas/diagramming surfaces from official GitHub repositories, README evidence, project/homepage pages, live web/GitHub searches, and GitHub metadata. This pass added tldr-skill, ChartPane, PowerPoint MCP by Ayushmaniar, mindmap-markmap-viewer, SimpleMindMap MCP Server, Diagram Designer, mcp-powerpoint, and Skill Atlas. The targeted scraper ran only against these eight new records, fetched ten official sources successfully with two expected MCP/App or npm endpoint authorization failures, and found three official examples, ten official preview assets, and three official docs links after scrubbing one signup/pricing link from the Diagram Designer research record.

Update on 2026-08-25: refreshed source-backed infographic, Slidev deck, live whiteboard, Mermaid rendering, Lucid diagram, Convex schema/dashboard, and Power BI report-authoring MCP surfaces from official GitHub repositories, README evidence, npm package metadata where available, live GitHub searches, and GitHub metadata. This pass added Epic Infographics, slidev-mcp, tl-draw-mcp, Mermaid MCP by fay-i, Lucid MCP Server, Convex MCP Visual, Power BI PBIR MCP, and pbix-mcp. The targeted scraper ran only against these eight new records, fetched eight official GitHub README sources successfully, observed two npm package-page 403 responses, and found ten official examples, fourteen official preview assets, and twenty-five official docs links with no presigned URLs or dummy assets merged.

Update on 2026-08-24: refreshed agent-native presentation skill systems, Korean typography deck generation, Codex presentation-image/PPTX workflows, HTML-to-editable-PPTX slide skills, browser-native React deck apps, AntV infographic slide generation, editorial infographic skills, and Claude memory knowledge-graph visualization from official GitHub repositories, project/homepage pages, README evidence, live GitHub searches, and GitHub metadata. This pass added clayz-presentation-skills, Korean Presentation Skill, generate-ai-presentations-skill, Dokki Slides, mzyx-presentation-skills, LangChat Slides, Editorial Infographics, and Claude Memory Knowledge Graph Visualizer. The targeted scraper ran only against these eight new records; after replacing two transient raw README timeouts with verified GitHub API/curl evidence and scrubbing Clayz external influence links, the merged records kept ten successful official fetches, one LangChat homepage certificate failure, fourteen official examples, twenty-one preview assets, and thirteen docs links.

Update on 2026-08-23: refreshed AI-native slide generation apps, editable PPTX IR tooling, consulting-deck skill suites, visual-explainer skills, code architecture change maps, Tableau lineage visualization, Google Slides-style agents, and web-native 3D presentation skills from official GitHub repositories, README evidence, product/homepage pages, live web/GitHub searches, and GitHub metadata. This pass added banana-slides, pptpress, AppAutomaton Presentation, visualkan, Hexwright, Tableau Lineage, open-gamma, and exploded-view. The targeted scraper ran only against these eight new records, fetched eleven official sources successfully with no failed fetches, and kept seven official examples, three official preview assets, and eighteen official docs links after scrubbing generic API-key setup links.

Update on 2026-08-22: refreshed agent knowledge-base visualizers, D3 and matplotlib MCP chart servers, database-to-chat chart MCP workflows, multi-agent desktop tool-call visualization, Claude Code skill dashboards, and project-status dashboard skills from official GitHub repositories, README evidence, project/homepage metadata, live GitHub searches, and GitHub metadata. This pass added lithium-kb, dataviz-mcp, TableKit, Harnss, Claude Plugins, project-tracker, and Visualization MCP Server. The targeted scraper ran only against these seven new records, fetched seven official GitHub README sources successfully with three homepage fetch failures (two npm package-page 403 responses and one harnss.app TLS failure), and found seven official preview assets plus two official docs links.

Update on 2026-08-21: refreshed HTML slide rendering/export, agent slide editing harnesses, local Markdown-to-document export, infrastructure diagram MCP servers, tokenomics dashboards, hosted doc-flow MCP utilities, personal-IP infographic skills, and branded social-infographic pipelines from official GitHub repositories, project pages, README evidence, live web/GitHub searches, and GitHub metadata. This pass added slideshot, slides-grab, docu.md Markdown Viewer, Infrastructure Diagram MCP Server, Azure Diagram MCP, Claude Code Usage Analyzer, ai-netcafe, ip-diagram-creator, and Content Pipeline. The targeted scraper ran only against these nine new records, fetched thirteen official sources successfully with one ai-netcafe homepage TLS failure while its official GitHub README fetched successfully, and found six official examples, twenty-two official preview assets, and twenty-four official docs links after scrubbing generic dependency docs and non-artifact sample links.

Update on 2026-08-20: refreshed agent artifact review, document/PPTX editing adapters, universal artifact runtimes, dashboard/report generation skills, web accessibility audit reports, and skill-index dashboards from official GitHub repositories, official README evidence, project homepages, live GitHub searches, and GitHub metadata. This pass added html-mcp-web, Helx, document-adapter, dashboard-it, chart-dashboard, web-accessibility-audit, and TOP-SKILLS. The targeted scraper ran only against these seven new records, fetched nine official sources successfully with no failed fetches, and found four official examples, fourteen official preview assets, and three official docs links after scrubbing one dependency link and one generic platform-doc link.

Update on 2026-08-19: refreshed chart-spec/MCP rendering, slide-editing research agents, chart/table OCR for slide material, HTML infographic skills, local setup dashboards, ECharts big-screen dashboard generation, and MCP Apps terminal rendering from official GitHub repositories, official README evidence, project pages, live web/GitHub searches, and GitHub metadata. This pass added Flint Chart, Talk-to-Your-Slides, chart-ocr-mcp, html-infographic, Claude Setup Dashboard, ECharts Bigscreen Skill, and mcp-apps-render. The targeted scraper ran only against these seven new records, fetched eight official sources successfully with no failed fetches, and found six official examples, twelve official preview assets, and nine official docs links after scrubbing two generic non-project docs links from the Flint record.

Update on 2026-08-18: refreshed source-backed deck, diagram, infographic, and dashboard/report tooling from official GitHub repositories, README/skill evidence, live GitHub searches, and GitHub metadata. This pass added DCC MCP PowerPoint, Diagram Builder, Reference HTML PPTX Skills, Hand-drawn Infographic Restyler, Jira OKR Dashboard MCP, Oracle FDI ADW AI Dashboard MCP, and High-Density Infographic Skill. The targeted scraper ran only against these seven new records, fetched all seven official sources successfully with no failed fetches, and found two official examples plus two official preview assets.

Update on 2026-08-17: refreshed thesis-defense PPTX generation, editable HTML/PPT authoring, social infographic/card skills, Google Workspace Slides MCP control, creative-work desktop agents, and image/PDF/PPTX-to-editable-PowerPoint reconstruction from official GitHub repositories, official README evidence, live web/GitHub searches, and GitHub metadata. This pass added Thesis Defense PPTX Skill, dashiai-ppt-skill, Frontend Slides Editable, XHS Images Skill, IG Card Generator, Google MCP, UseIt Agent, and image2editable. The targeted scraper ran only against these eight new records, fetched all eight official GitHub README sources successfully with no failed fetches, and found four official examples, twenty-nine official preview assets, and two official docs links after scrubbing a credited template dependency and non-artifact mascot images.

Update on 2026-08-16: refreshed local-first AI HTML/PPT authoring, article illustration skills, academic Beamer and native-PPTX skills, Go chart/MCP rendering, and Microsoft MCP interactive UI samples from official GitHub repositories, official README evidence, project homepages, live web/GitHub searches, and GitHub metadata. This pass added Oh My PPT, Smart Illustrator, Beamer Skill, PowerPoint Slides Skill, DataViz by SCKelemen, and Microsoft MCP Interactive UI Samples. The targeted scraper ran only against these six new records, fetched seven official sources successfully with no failed fetches, and found twenty-one official preview assets plus six official docs links after scrubbing course/dependency links that were not project examples.

Update on 2026-08-15: refreshed local data-visualization MCP tooling, template-backed PDF report generation, regulated Workiva reporting MCP workflows, reusable Office-reporting contracts, Mermaid/Markdown-to-PDF rendering, Cortex memory/session/codebase visualization, and Claude Code profiling reports from official GitHub repositories, official README evidence, homepage metadata, live GitHub searches, and GitHub metadata. This pass added root-ext-viz, Re:port Flow MCP, regulated-reporting-mcp, Office Reporting MCP Kit, PDF Reporter MCP, Hypermnesia MCP Viz, and quickai. The targeted scraper ran only against these seven new records, fetched nine official sources successfully with one npm package-page 403, and found three official examples, thirteen docs links, and nine kept preview assets after scrubbing non-artifact personal/homepage images.

Update on 2026-08-14: refreshed guarded infographic skills, evidence-backed LinkedIn visual lead-magnet workflows, Google Slides-to-HTML presenter export, Markdown-native presentation editing, privacy-first browser dashboards, and Power BI PBIX/PBIP authoring MCP surfaces from official GitHub repositories, product pages, README evidence, live web/GitHub searches, and GitHub metadata. This pass added infographic by remybroun, publiar-lead-magnet, publiar-mcp, gslides-2-html-presenter, Kova, DataPulse Studio, and powerbi-pbix-mcp. The targeted scraper ran only against these seven new records, fetched eleven official sources successfully with no failed fetches, and found three official examples, sixteen official preview assets, and one official docs link after scrubbing a Google sign-in redirect and a missing placeholder demo GIF.

Update on 2026-08-13: refreshed Markdown export/rendering utilities, codebase knowledge-graph skills, legacy-code C4 documentation MCP tooling, curated Agent Skills collections, and finance/trading dashboard-report workflows from official GitHub repositories, product/documentation pages, README evidence, live GitHub searches, and GitHub metadata. This pass added Markdown Exporter, Graphify, AgentDoc, ClaudeSkills by StarU, and Claude Trading Skills. The targeted scraper ran only against these five new records, fetched nine official sources successfully with no failed fetches, and found twelve official examples, sixteen official preview assets, and twenty-two official docs links after scrubbing generic marketplace, platform-doc, scheduling, third-party tutorial, and generic Open Graph links.

Update on 2026-08-12: refreshed deck-cleanup skills, paper-to-video sharing pipelines, remote PowerPoint MCP/API generation, Mermaid-to-image/draw.io rendering, YAML-governed infographic generation, deterministic chart protocols, agent-native slide apps, lab-meeting reporting, video-to-slide recovery, and lecture-to-notes viewers from official GitHub repositories, product pages, README evidence, live web/GitHub searches, and GitHub metadata. This pass added humanize-presentations, Paper Share Skills, SlideForge MCP, mermaid-mcp by tci-nebula, YAML Infographic, Open Visualization Protocol, Vela Slides, Lab Meeting Report Skill, Echo Slides Skill, and lecture-to-notes. The targeted scraper ran only against these ten new records, fetched sixteen official sources successfully with no failed fetches, and found thirty-eight official examples, fifteen official preview assets, and thirty official docs links.

Update on 2026-08-11: refreshed local visual-asset skills, Gemini-backed MCP visual generation, Mermaid diagram export plugins, cross-agent skill registries, and Claude Code subagent indexes from official GitHub repositories, project READMEs, product pages, live web/GitHub searches, and GitHub metadata. This pass added visual-assets, Gemini MCP, mermaid-diagram-to-image, open-agent-hub, and Awesome Claude Code Subagents. The targeted scraper ran only against these five new records, fetched six official sources successfully with no failed fetches, and found twelve official docs links plus five artifact preview assets after scrubbing non-project homepage media, sponsor images, and setup-key URLs.

Update on 2026-08-10: refreshed presentation visual-QA skills, infographic/image-generation skills, DuckDB/Databricks visualization MCP, scientific poster/deck skills, Google Slides redesign automation, branded PPTX deck generation, PDF-to-editable-slide conversion, and bitmap-slide reconstruction surfaces from official GitHub repositories, README evidence, live web/GitHub searches, and GitHub metadata. This pass added ktundwal presentation-skills, Infographic Skill by kseriri, Claude Visual Generator, MCP Data Visualization Server, BERIL Presentation Maker Skill, google-slides-skill, deck-builder skill, pdf2slides, and PPT Visual Reconstruction. The targeted scraper ran only against these nine new records, fetched all nine official GitHub README sources successfully, and found four official examples, five official effect assets, and nine official docs links; public credential setup documentation links were reviewed as docs references, not credentials.

Update on 2026-08-09: refreshed AI slide-skill, data-visualization skill, analytics-dashboard MCP, SQL visualization, marketing infographic concept, PowerPoint parsing, and macOS Office automation surfaces from official GitHub repositories, README evidence, product/gallery pages, and GitHub metadata. This pass added make-slide, next-slide, karthik-data-visualization-skill, Countly MCP Server, MCP-SQL-Visualization, static-ad-concept-generator, PowerPoint Analyzer MCP Server, and macOS Office365 MCP Server. The targeted scraper ran only against these new records and found nine fetched official sources with no failed fetches.

Update on 2026-06-14: the scope was broadened from presentation/codebase examples to the larger category of "complex content to human-readable visual, explanatory, and report artifacts." PPT is now treated as one output surface, not the whole domain.

Second update on 2026-06-14: the README was reorganized into three explicit axes: information source, tool form, and output artifact. This pass added more web/news/intelligence and knowledge-base tools so the catalog is not centered only on papers, decks, and codebases.

Update on 2026-06-16: refreshed the presentation-agent and diagram-agent surface from official GitHub repositories and project pages. This pass added Azure's multi-agent presentation sample, Marp MCP, pptx-tools, DeepDiagram, and AI-Presentation-Builders-Index.

Update on 2026-06-17: refreshed the data-dashboard, GenBI, chart-skill, OSS analytics, and scripted Mermaid support surface from official GitHub repositories, docs, package metadata, and project pages. This pass added WrenAI, AntV chart-visualization-skills, OSSInsight, and GenAIScript.

Update on 2026-06-18: refreshed agent-facing chart, Mermaid, Markdown visualization, and scientific plotting support from official GitHub repositories, npm package links, and dataset pages. This pass added AntV mcp-server-chart, hustcc mcp-mermaid, Markdown Viewer Agent Skills, and AgentFigureGallery.

Update on 2026-06-19: refreshed presentation MCP, local code-wiki, and agent rendering/export surfaces from official GitHub repositories, README files, npm package links, and product pages. This pass added Alai MCP Server, mcp-ppt, local-deepwiki-mcp, and mcp-media-forge.

Update on 2026-06-20: refreshed paper-figure, NotebookLM artifact, content-to-visual, and AI-friendly infographic rendering surfaces from official GitHub repositories and project pages. This pass added Academic Figures, NotebookLM AI Plugin, Visualize, Visual Explainer Skill, and AntV Infographic.

Update on 2026-06-21: refreshed academic-illustration, GenBI/chart-component, AI diagram, and agent-presentation surfaces from official GitHub repositories, docs, project pages, and package/demo pages. This pass added PaperBanana, Vanna, VMind, Semiotic, next-ai-draw-io, and Slides AI Plugin.

Update on 2026-06-23: refreshed agent presentation, diagram MCP, preview-skill, and skill-index surfaces from official GitHub repositories, project docs, topic pages, and GitHub metadata. This pass added slidemason, cc-slidev, UML-MCP, Kroki-MCP, Preview Skills, and awesome-claude-skills.

Update on 2026-06-24: refreshed visual-explainer, infographic-skill, programmatic data-animation, and documentation-skill surfaces from official GitHub repositories and README evidence. This pass added visual-explainer, baoyu-skills, aiz-infographic, ascii-canvas, data-animation-skills, and daymade-claude-code-skills.

Update on 2026-06-25: refreshed agent-native dashboard, presentation, codebase-map, video-rendering, and editorial-visualization surfaces from official GitHub repositories, README evidence, release metadata, and project docs. This pass added hbr-style-visualization, PptxGenJS-mcp-server, md-slides, deckset-claude-skill, GitNexus, mcp-dashboards, and HyperFrames.

Update on 2026-06-26: refreshed PowerPoint automation, data-analysis assistant, repository reporting dashboard, and hosted design-product surfaces from official GitHub repositories, NuGet metadata, product pages, and official announcement pages. This pass added PptMcp, Claude Data Analysis Assistant, wshm, and Claude Design.

Update on 2026-06-27: refreshed diagram MCP App, draw.io, Excalidraw, and Mermaid preview surfaces from official GitHub repositories, hosted MCP endpoints, npm package metadata, and official README documentation. This pass added drawio-mcp, Excalidraw MCP, and Claude Mermaid.

Update on 2026-06-29: refreshed desktop/office agents, HTML slide skills, Mermaid skills, medical-scientific skill libraries, and creative presentation/video skill stacks from official GitHub repositories, README evidence, product pages, and GitHub metadata. This pass added LobsterAI, Garden Skills, ai-agents-skills, keynote-slides-skill, Claude Office Skills, Mermaid Skill for Claude Code, OpenClaw Medical Skills, and Awesome HTML Slide Skills.

Update on 2026-06-30: refreshed paper-figure skills, narrated HTML presentation skills, live PowerPoint MCP control, and mind-map MCP surfaces from official GitHub repositories, README evidence, product pages, and GitHub metadata. This pass added PaperBanana Skills, Present, ppt-mcp, Mapify MCP Server, and mind-map-mcp.

Update on 2026-07-02: refreshed agent visual surfaces, Google Slides MCP control, multi-format document MCP generation, Marp slide skills, and Typst document/presentation skills from official GitHub repositories, README evidence, and GitHub metadata. This pass added Sideshow, google-slides-mcp, DocGem MCP, Marp Slide Creator, marp-slides, and typst-claude-skill.

Update on 2026-07-03: refreshed academic and narrative presentation skills, image/HTML slide-deck skills, Mermaid validation MCP support, and Grafana dashboard MCP support from official GitHub repositories, README evidence, license files, and GitHub metadata. This pass added academic-pptx-skill, high-quality-slides, Presentation Skill, presentation-writing-claude-skill, mermaider, and mcp-grafana.

Update on 2026-07-10: refreshed infographic skills, Metabase dashboard skills, data-storytelling skill collections, and data-visualization MCP/library surfaces from official GitHub repositories, README evidence, PyPI metadata, and GitHub metadata. This pass added Infographics Skill, Metabase Dashboard Skill, Data Analytics Skills for Claude, viz-mcp, data-visualization-mcp-server, and DataViz.

Update on 2026-07-11: refreshed local-first design workspaces, one-page infographic skills, PowerPoint generation MCP servers, and QuickChart-backed visualization MCP surfaces from official GitHub repositories, product pages, README evidence, and GitHub metadata. This pass added Open Design, print-onepager-skill, visual-note-card-skills, Presentation Gen MCP Server, 2slides MCP Server, PPT-MCP, and QuickChart MCP Server.

Update on 2026-07-12: refreshed local Markdown-to-skill/document export, Figma Slides and design-system MCP, Figma slide generation, open-source slide-generation API/MCP, and live PowerPoint COM automation surfaces from official GitHub repositories, product docs, README evidence, and GitHub metadata. This pass added MarkSight, PowerPointMcp, Figma Console MCP, slide-mcp, figma-slides-mcp, and Slideia.

Update on 2026-07-13: refreshed data-dashboard MCP Apps, Python visualization display servers, HoloViz/amCharts assistant references, Mermaid-Claude integrations, and agent diagram/consulting-visual skills from official GitHub repositories, project docs, README evidence, HoloViz announcement material, and GitHub metadata. This pass added Elastic MCP Dashbuilder, Chart Canvas, Panel Live Server, HoloViz MCP, amCharts 5 MCP Server, mermaid-diagram-claude-code, System Design Visualizer, Strategy Consulting Visualization Skill, and Diagram Creator Skill.

Update on 2026-07-14: refreshed NotebookLM artifact automation, business data-analysis agents, product analytics MCP, and interactive Mermaid MCP/App renderers from official GitHub repositories, product docs, README evidence, PyPI metadata, and GitHub metadata. This pass added notebooklm-skill, NotebookLM MCP, Data-Analysis-Agent, Amplitude MCP Server, Sailor, and Mermaid MCP App.

Update on 2026-07-15: refreshed AI report/dashboard builders, low-code visualization apps, generative UI frameworks, AntV visualization MCP support, PowerPoint generation MCP servers, and Figma Slides agent skills from official GitHub repositories, product docs, README evidence, and GitHub metadata. This pass added JimuReport, Vizro, OpenGenerativeUI, mcp-server-antv, Deckbuilder, figma-use-slides, and slidespeak-mcp.

Update on 2026-07-16: refreshed local-first agent workspaces, native Office document engines, browser-editable deck skills, narrated web decks, network and draw.io diagram MCP tools, and Django schema visualization from official GitHub repositories, README evidence, PyPI/marketplace metadata, and GitHub metadata. This pass added iPolloWork, edit2docs, dashi-ppt-skill, deck-factory, econ-slides-skill, voiceover-deck, MCP Office Documents Server, Django ORM Lens, Draw.io MCP Plugin, and Network Sketcher.

Update on 2026-07-17: refreshed local Office/PPTX automation and conversion surfaces from official GitHub project pages and repository evidence. This pass added OfficeCLI, image-to-editable-ppt-skill, dom-to-pptx, MinerU2PPT, ppt-rs, html2pptx, and office-editor-mcp. The shell-targeted scraper was run for only these entries but raw GitHub/homepage DNS resolution failed in the sandbox, so the merged research records keep browser-verified official GitHub page evidence instead of the failed scraper output.

Update on 2026-07-18: refreshed agent-native design, presentation, daily visual-news, brand-runtime, browser media-generation, and skill-index surfaces from official GitHub repositories, project pages, GitHub Pages demos, release media, and GitHub metadata. This pass added ai-frontier-daily, slide-wright, Terry-slide-gen, Huashu Design, brandsystem-mcp, Mediator, and trending-claude-skills. The targeted scraper ran only against these new records and all 11 official sources returned successfully; one unrelated Huashu README asset and one generic MDN link were scrubbed before merging.

Update on 2026-07-20: refreshed reviewable deck-as-code, HTML-to-infographic capture, Markdown-to-PPT/HTML compilation, local PowerPoint MCP automation, and chart-generation MCP surfaces from official GitHub repositories, npm package pages, live demos, README evidence, and GitHub metadata. This pass added NodeSlide, BriefPress, Lutrin, powerpoint-mcp, and MCP Chart Server. The targeted scraper ran only against these new records; one `.env.example` setup link was scrubbed from NodeSlide's example list before merging.

Update on 2026-07-22: refreshed agent-native slide skills, PowerPoint validation/repair MCPs, HTML report skills, diagram skills, and motion-graphics skills from official GitHub repositories, README evidence, and GitHub metadata. This pass added zifeiyu-ppt-skill, slides-from-video, claude-code-deck-skill, animated-diagram, deckproof-mcp, Muse, vibe-diagram, tech-diagram, HTML Express, and remotion-motion-graphics-skill. The targeted scraper ran only against these new records; a language README link, a generic YouTube channel link, and generic GitHub documentation links were scrubbed before merging.

Update on 2026-07-24: refreshed research-notebook, agent presentation, data-to-report, codebase-report, and design-index surfaces from official GitHub repositories, README evidence, live demo pages, and GitHub metadata. This pass added DecipherIt, getihu-p2h2p, Talksmith, skill_doc2ppt, ppt-agent-skill, slide-creator, AI-Report-Generator, PedroReports, NodeSecure Report, and awesome-claude-design. The targeted scraper ran only against these new records; two rendered Talksmith JavaScript placeholder URLs plus generic dependency/help links were scrubbed before merging.

Update on 2026-07-28: refreshed AI-native chart/report skills, marketing and summary report skills, local PPTX studios, mind-map MCP tools, browser mind-map apps, and codebase knowledge-map MCP surfaces from official GitHub repositories, product pages, README evidence, and GitHub metadata. This pass added mviz, AI Marketing Suite for Claude Code, AI Summary Skill for Claude Code, ai-pptx-generator-studio, Mind Map Wizard, Markmap MCP Server, and AI Mind Map. The targeted scraper ran only against these new records; generic Skool and Lynote homepage effect assets were scrubbed before merging, and Markmap's official sample SVG was kept as the artifact preview.

Update on 2026-07-29: refreshed agent-native presentation packs, PPTX/Office MCP engines, Power BI report skills, Draw.io automation, document-template generation, and Java architecture-discovery artifacts from official GitHub repositories, project pages, README evidence, PyPI/npm package pages, and GitHub metadata. This pass added presentation-skill-pack, many-ppt-skills, Power BI Skills for Claude Code, PPTX Generator MCP Server, Draw.io MCP Server, Carbone MCP Server, AIOffice, Architecture Discovery MCP, and DeepSeek-PPT-skill. The targeted scraper ran only against these new records; generic PyPI/packaging documentation links from the Architecture Discovery package page were scrubbed before merging.

Update on 2026-07-30: refreshed mind-map/concept-map skills, architecture and draw.io diagram skills, animated SVG diagrams, AI dashboard generators, Sigrid templated reports, and PowerPoint slide-authoring MCP tools from official GitHub repositories, project pages, README evidence, live demos, and GitHub metadata. This pass added Mind Map Generator Skill, LLMapper Skill, Architecture Diagram Generator, FlowForge, Dashmotion, DashGen, AI Dashboard Generator, Sigrid Report Generator, and Slides MCP Server. The targeted scraper ran only against these new records; generic dependency docs, an external social tutorial link, a contributing guide, and an authentication documentation page were scrubbed before merging.

Update on 2026-08-01: refreshed Excalidraw/draw.io diagram agents, architecture-review report generators, scientific figure pipelines, Word-to-Mermaid conversion, slide-reconstruction skills, and data-dashboard/report utilities from official GitHub repositories, README evidence, demo pages, Microsoft article links, and GitHub metadata. This pass added MCP Diagram Agent, Excalidraw Icons MCP, Universal AI Dashboard Generator, Architecture Review Agent Sample, CloudPedagogy Word-to-Mermaid Renderer, Slide Alchemy, statement-to-tikz, FigureWeave, GenAI Drawio Creator, and FlowDoc. The targeted scraper ran only against these new records; generic GitHub/Next.js documentation links, a personal avatar asset, and a non-project homepage were scrubbed before merging.

Update on 2026-08-02: refreshed agent-native presentation skills, TV/signage presentation MCP workflows, AWS/cloud architecture diagram MCP apps, web-analytics dashboards, workforce-data dashboards, AI slide studios, and presentation-skill indexes from official GitHub repositories, project pages, live demos, README evidence, and GitHub metadata. This pass added DeckMason, Sven presentation-skills, Interactive Presentation Skill, InfoSlides.MCP, AWS Architecture Diagram MCP, Cloud Diagram MCP App, GA4 Dashboard MCP, Workforce Data Explorer, Aniya Studio, and awesome-presentation-skills. The targeted scraper ran only against these new records; API-token documentation links were reviewed as docs references, not secrets, and no presigned URLs or placeholder assets were merged.

Update on 2026-08-03: refreshed natural-language MCP dashboards, marketing-report MCP workflows, multi-format report renderers, Claude Code diagram skills, and AntV Infographic MCP Apps from official GitHub repositories, project pages, README evidence, demo links, and GitHub metadata. This pass added Luminon MCP Dashboard, MCP Reportes, Egile MCP Reporter, drawing-skills, and Infographic MCP App. The targeted scraper ran only against these five new records; a duplicate google-slides-mcp candidate was rejected before merging, and no presigned URLs, placeholder assets, or token-looking links were merged.

Update on 2026-08-04: refreshed LaTeX Beamer, Markdown/Slidev deck MCP servers, multi-platform presentation skills, Gamma API presentation MCP workflows, data/chart communication skills, Copilot deck agents, and Mermaid architecture diagram MCP support from official GitHub repositories, README evidence, project docs, and GitHub metadata surfaced through live web search. This pass added Beamer-MCP, mdslides-mcp-server, Slidev MCP Server, Presentation Pro Designer, Gamma MCP Server, delafuente-skills, Slide Builder, and Archy. GitHub API and raw fetches were intermittently limited by TLS handshakes from the shell, so the merged research records use browser-verified official GitHub page evidence and only official repo/docs links.

Update on 2026-08-05: refreshed AI-native BI, Power BI dashboard automation, SEO client reporting, geospatial briefing, Manim explainer-video, video-to-mind-map, Scapple mind-map, and Mermaid rendering surfaces from official GitHub repositories, README evidence, GitHub metadata, and live web/GitHub searches. This pass added DeepBI, trRUSTt, SEO Client Report Skill, groundstation, 3brown1blue, Video Analysis MCP Service, mcp-scapple, and Mermaid MCP Server by Narasimha. The targeted scraper ran only against these eight new records; the DeepBI commercial homepage was excluded after review because the repository README/user manual supplied cleaner BI-platform evidence, and the npm package page for mcp-scapple returned 403 while the GitHub README and official example assets fetched successfully.

Update on 2026-08-06: refreshed Metabase/BigQuery reporting automation, HoloViz MCP dashboard generation, visual documentation skills, and Claude Code data-visualization agent surfaces from official GitHub repositories, README/skill-file evidence, npm package links, GitHub metadata, and live web/GitHub searches. This pass added Metabase AI Assistant, holoviz-viz-mcp, uc-bq-claude-skill, Visual Documentation Plugin, and Claude Code Toolkit Data Visualization Agent. The targeted scraper ran only against these five new records; npm package pages returned 403 for the two package homepages, while all GitHub README/skill-file sources fetched successfully and no presigned URLs, placeholder assets, or noisy badge links were merged.

Update on 2026-08-07: refreshed MCP chart/dashboard embedding, Superset dashboard automation, agentic BI, Power BI AI-adoption dashboards, PPTX rendering/editing, Office document engines, and Copilot-in-Office add-in surfaces from official GitHub repositories, README evidence, product/docs pages, package metadata, and GitHub metadata. This pass added mcp-charts, mcp-superset, Lightdash, AI-in-One Dashboard, pptx-viewer, OfficeIMO, office_oxide, and Office Coding Agent. The targeted scraper ran only against these eight new records; generic PyPI packaging docs/tutorials from the mcp-superset package page plus non-artifact social-card images were scrubbed before merging, while all GitHub README and official docs/homepage sources fetched successfully.

Update on 2026-08-08: refreshed codebase-diagram, Mermaid/Kroki diagram rendering, PowerPoint MCP automation, README infographic, research text-to-diagram, Whimsical whiteboard, and local document-wiki surfaces from official GitHub repositories, README evidence, live web/GitHub searches, and GitHub metadata. This pass added MCP Diagram Server, Blueprint MCP, PowerPoint Automation MCP, Diagram Bridge MCP, README Generator Skill, DiagrammerGPT, Whimsical MCP Server, Noodles, and LLM Wiki. The targeted scraper ran only against these nine new records; all nine official GitHub README sources fetched successfully, and no presigned URLs, placeholder links, or non-project evidence were merged.

## Search Surfaces

- GitHub repository search through `gh search repos` and `gh api search/repositories`.
- GitHub topic pages and topic search.
- Web search for commercial sites, docs, blog announcements, and product pages.
- Existing awesome lists and skill registries.
- Reverse lookup from high-signal projects into related terms such as `agent skill`, `MCP`, `paper`, `report`, `infographic`, `graphical abstract`, `Mermaid`, `PowerPoint`, `codebase visualization`, and `data visualization`.

## GitHub Query Families

Deck and PowerPoint:

- `topic:powerpoint-generation`
- `topic:slide-generator ai`
- `topic:presentation-generator ai`
- `topic:ai-presentation-generator`
- `AI PowerPoint generator`
- `LLM PPTX generator`
- `agent presentation generator`
- `MCP PowerPoint presentation`
- `agent skill presentation pptx`

Codebase maps:

- `topic:codebase-visualization`
- `topic:code-visualization llm`
- `codebase diagram llm`
- `repository visualization llm`
- `Github repository diagram AI`
- `architecture diagram llm codebase`

Diagram generation:

- `topic:mermaid llm`
- `mermaid ai agent`
- `text to diagram llm`
- `site:github.com "SKILL.md" "Mermaid" "Claude Code" "Codex"`
- `site:github.com "SKILL.md" "codebase" "visualization" "Claude Code"`

Data visualization:

- `topic:ai-dashboard`
- `data visualization llm agent`
- `csv visualization ai agent`
- `dashboard builder llm`

Paper, research, and document artifacts:

- `AI research paper to infographic LLM`
- `paper to poster LLM GitHub research paper visualization`
- `research paper to report LLM agent GitHub`
- `paper to blog LLM GitHub arxiv`
- `paper-2-web SKILL.md`
- `Paper2Any`
- `paper-slides SKILL.md`
- `paper to infographic SKILL.md`
- `paper2slides`
- `graphical abstract AI research paper github`
- `graphical abstract generator LLM`
- `scientific schematics agent skill`
- `mindmap generator LLM document GitHub`

Web, news, intelligence, and knowledge-base artifacts:

- `stanford oval storm llm knowledge curation github report article official`
- `Perplexica open source AI search engine answers sources GitHub`
- `Scira AI GitHub open source AI search engine`
- `open-notebook GitHub NotebookLM alternative official docs`
- `SurfSense open source NotebookLM alternative GitHub report sources`
- `AI news monitoring dashboard report generator GitHub LLM visualization`
- `site:github.com news intelligence agent LLM dashboard report charts`
- `site:github.com market intelligence agent LLM report visualization charts news`
- `site:github.com threat intelligence mind map GPT report URL PDF`

Document extraction and representation:

- `PDF to markdown LLM ready scientific papers GitHub`
- `scientific paper parser PDF to JSON GitHub`
- `document parser PDF markdown LLM GitHub`
- `paper PDF to mind map LLM`

Skill discovery:

- `site:github.com "SKILL.md" "PowerPoint" "Codex" "Claude Code"`
- `site:github.com "agent skill" "PowerPoint" "PPTX" "Claude Code"`
- `site:github.com "SKILL.md" "Mermaid" "Claude Code" "Codex"`

## Web Query Families

Presentation websites:

- `AI presentation generator Gamma Tome Beautiful.ai Canva Decktopus SlideSpeak website`
- `Tome AI presentation generator website export PowerPoint`
- `Beautiful.ai AI presentation maker official`
- `Decktopus AI presentation maker official`
- `Presentations.AI AI presentation PowerPoint export`

Diagram and whiteboard websites:

- `AI diagram generator website Mermaid Chart Napkin AI Eraser Whimsical FigJam AI`
- `Napkin AI text to visual diagrams presentations`
- `Eraser AI diagram generator plain English code snippets`
- `Lucidchart AI diagram generator text prompt`
- `Miro AI diagram flowchart mind map prompt`

Codebase products:

- `AI codebase visualization GitHub diagram website GitDiagram`
- `DeepWiki AI codebase documentation website GitHub repository`
- `CodeBoarding codebase visual map LLM architecture diagrams`
- `CodeSee codebase map AI visualization developer`

Paper and research products:

- `AI research paper visual summary website paper to infographic`
- `paper to infographic AI tool research paper visual summary`
- `AI paper to report website research assistant generates reports`
- `NotebookLM paper report mind map briefing document sources AI`
- `SciSpace infographic maker research notes export PPTX SVG`
- `graphical abstract AI generator research paper`

Literature-map products:

- `Open Knowledge Maps AI literature visualization official`
- `Connected Papers visual literature map research papers official`
- `ResearchRabbit literature discovery visualization official`
- `Litmaps literature review map citation visualization official`

Infographic and visual-report products:

- `Piktochart AI infographic generator uploaded content`
- `Venngage AI infographic generator document report`
- `Jeda AI infographic generator PDF report article`
- `Infogram AI visuals chart suggestions interactive stories`

Programmatic video and motion-explainer tools:

- `html-video GitHub html-video`
- `"html-video" "GitHub"`
- `"html to video" "GitHub"`
- `site:github.com "programmatic video" "HTML" "MP4" "agent"`
- `site:github.com "AI Video Engine" "JSON timeline" "Scene components" "HTML/MP4"`
- `site:github.com "Turn HTML" "video" "Puppeteer" "ffmpeg" "agent"`

Presentation-agent and diagram-agent refresh:

- `site:github.com AI agent presentation builder PPTX markdown slides MCP 2026`
- `site:github.com LLM diagram agent mermaid visualization 2026`
- `site:github.com AI research report dashboard agent visualization 2026`
- `site:github.com AI multi agent presentation builder Azure Samples`
- `Marp MCP GitHub AI agents build edit Marp slide decks structured tools`
- `qmd_to_pptx editable PowerPoint Mermaid equations`
- `site:github.com "agentic GenBI" dashboard SQL charts`
- `site:github.com "chart visualization skills" AntV agent`
- `site:github.com "natural language" GitHub data visualizations OSSInsight`
- `GenAIScript Mermaid diagrams repair PDF CSV official docs`
- `mcp-server-chart AntV MCP skills chart generation official`
- `mcp-mermaid GitHub Mermaid MCP AI diagram chart`
- `Markdown Viewer Agent Skills diagrams visualizations Markdown GitHub`
- `AgentFigureGallery scientific plotting skill Codex Claude Code official`
- `site:github.com MCP presentation slides generator AI PowerPoint 2026`
- `getalai alai-mcp-server AI presentation maker MCP official`
- `mcp-media-forge MCP Mermaid D2 Graphviz Vega HTML slides official`
- `local-deepwiki-mcp local DeepWiki MCP Mermaid PDF export official`
- `mcp-ppt PowerPoint MCP python-pptx official`

## Selection Heuristics

Included if at least one is true:

- The project creates or edits a visual/presentation artifact.
- The project turns a paper or research topic into a figure, graphical abstract, poster, report, web explainer, course, briefing, or literature map.
- The project gives an agent deterministic access to a visual artifact format.
- The project turns a codebase, document, dataset, or prose into a visual map, diagram, dashboard, wiki, course, or deck.
- The project turns prompts, articles, repositories, structured timelines, or web/HTML compositions into reproducible MP4/video explainers through an agent-facing workflow.
- The project turns business databases, warehouse schemas, or open-source event datasets into SQL-backed charts, dashboards, rankings, and shareable analytics views.
- The project packages chart, infographic, graph, or Mermaid rendering expertise as reusable agent skills or scriptable LLM workflows.
- The project parses papers/documents into a structured representation that is a direct substrate for downstream visual or report generation.
- The project is a major registry that helps discover relevant tools.
- The project is a widely used rendering primitive that LLMs commonly target.

Excluded if:

- It is only a generic agent framework with no presentation or visualization surface.
- It is only a generic charting or slide library with no agent relevance.
- It is a one-off toy demo with no clear reuse path.
- It primarily generates raw images or video without a structured presentation, diagram, report, paper, editable output, reproducible timeline, or agent-operable rendering workflow.

## Similar Efforts Found

- [Awesome-Powerpoint-AI-Agents](https://github.com/ishandutta2007/Awesome-Powerpoint-AI-Agents) is closest to a direct PowerPoint-agent list, but it is narrower than this repository.
- [awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills), [awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills), and [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) are broad skill registries, useful for discovery but not focused on visualization/presentation.
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) is the best broad MCP discovery surface.
- [worldbench/awesome-ai-auto-research](https://github.com/worldbench/awesome-ai-auto-research) is useful for the broader AI auto-research landscape, including paper-to-slides/posters/videos/websites/social outputs.
- [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills), [claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer), and related academic skill collections are strong skill-registry surfaces for paper/report/figure workflows.
- [nexu-io/html-video](https://github.com/nexu-io/html-video), [ChaosRealmsAI/NextFrame](https://github.com/ChaosRealmsAI/NextFrame), [BintzGavin/helios](https://github.com/BintzGavin/helios), [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage), and [alecs5am/ralphy](https://github.com/alecs5am/ralphy) form a useful agent/programmatic-video cluster for HTML, structured timelines, and local MP4 rendering.
- [antvis/mcp-server-chart](https://github.com/antvis/mcp-server-chart), [hustcc/mcp-mermaid](https://github.com/hustcc/mcp-mermaid), [markdown-viewer/skills](https://github.com/markdown-viewer/skills), and [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery) are useful support surfaces for agents that need chart, Mermaid, Markdown-native visualization, or scientific plotting references before generating final artifacts.
- [getalai/alai-mcp-server](https://github.com/getalai/alai-mcp-server), [ltc6539/mcp-ppt](https://github.com/ltc6539/mcp-ppt), [UrbanDiver/local-deepwiki-mcp](https://github.com/UrbanDiver/local-deepwiki-mcp), and [PavelGuzenfeld/mcp-media-forge](https://github.com/PavelGuzenfeld/mcp-media-forge) fill MCP gaps around hosted presentation generation, local PowerPoint creation, private repo wiki/codemap generation, and deterministic rendering/export for diagrams, charts, HTML pages, and slide decks.
- Commercial comparison pages around Gamma, Canva, Beautiful.ai, Decktopus, and Presentations.AI are plentiful, but most compare products rather than agent-native workflows.

## Added in the Three-Axis Pass

- [STORM](https://github.com/stanford-oval/storm): web/search to long-form cited report.
- [Open Notebook](https://github.com/lfnovo/open-notebook): open-source NotebookLM-style document and knowledge-base workflow.
- [SurfSense](https://github.com/MODSetter/SurfSense): open-source multi-source knowledge/research assistant.
- [Mapify](https://mapify.so/): documents, webpages, videos, and papers to mind maps.
- [TI-Mindmap-GPT](https://github.com/format81/TI-Mindmap-GPT): threat intelligence sources to mind maps, IOC tables, timelines, and reports.
- [Market-Intelligence-Agent](https://github.com/vikas-kashyap97/Market-Intelligence-Agent): live market data and news to charts and strategic summaries.
- [World Monitor](https://github.com/FutureSpeakAI/agent-fridays-global-intelligence-monitor): global news and infrastructure monitoring dashboard.
- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot): financial analysis agents and research reports.
- [Scira](https://github.com/zaidmukaddam/scira): open-source cited web search assistant.
- [Vane](https://github.com/ItzCrazyKns/Vane): open-source AI answering engine.
- [html-video](https://github.com/nexu-io/html-video): agent-native HTML/storyboard to local MP4 workflow for prompts, articles, and GitHub repos.
- [NextFrame](https://github.com/ChaosRealmsAI/NextFrame): JSON composition to live editor/runtime and MP4 export.
- [Helios](https://github.com/BintzGavin/helios): web-standards programmatic video engine where CSS animations render to MP4.
- [OpenMontage](https://github.com/calesthio/OpenMontage): agentic video production system covering research, scripting, assets, footage, editing, and rendering.
- [ralphy](https://github.com/alecs5am/ralphy): agent-driven AI video runtime with HyperFrames rendering, model routing, logs, and quality gates.

## Added in the 2026-06-16 Daily Refresh

- [AI Multi-Agent Presentation Builder](https://github.com/Azure-Samples/ai-multi-agent-presentation-builder): Semantic Kernel and Azure OpenAI sample that uses multiple agents to produce downloadable PPTX decks.
- [Marp MCP](https://github.com/masaki39/marp-mcp): MCP server and Claude Code skill for creating and editing Marp presentations with agent assistance.
- [pptx-tools](https://github.com/jongalloway/pptx-tools): .NET MCP server and CLI for agent-native PowerPoint reading, editing, extraction, and generation.
- [DeepDiagram](https://github.com/LingyiChen-AI/DeepDiagram): open-source agentic visualization platform for mind maps, flowcharts, ECharts, Draw.io, Mermaid, and infographics.
- [AI-Presentation-Builders-Index](https://github.com/danielrosehill/AI-Presentation-Builders-Index): focused index of open, self-hosted, and agent-driven presentation builders, skills, MCP servers, renderers, and parsers.

## Added in the 2026-06-17 Daily Refresh

- [WrenAI](https://github.com/Canner/WrenAI): open context layer for agents over business data with semantic context, governed SQL, and GenBI/dashboard workflows.
- [chart-visualization-skills](https://github.com/antvis/chart-visualization-skills): AntV skill collection for agent-generated charts, infographics, narrative data reports, S2 tables, G2 charts, and G6 graphs.
- [OSSInsight](https://github.com/pingcap/ossinsight): open-source GitHub event analytics engine with natural-language data explorer, SQL, visualizations, repo analytics, rankings, and trend dashboards.
- [GenAIScript](https://github.com/microsoft/genaiscript): scriptable LLM workflow framework that ingests PDFs, DOCX, CSV, XLSX, files, and code and can generate/repair Mermaid diagrams.

## Added in the 2026-06-19 Daily Refresh

- [Alai MCP Server](https://github.com/getalai/alai-mcp-server): hosted AI presentation-maker MCP endpoint plus local wrapper for generating, editing, exporting, and adding speaker notes to decks.
- [mcp-ppt](https://github.com/ltc6539/mcp-ppt): Python MCP server for creating, editing, saving, outlining, and exporting PowerPoint presentations with slides, images, tables, and SVG insertion.
- [local-deepwiki-mcp](https://github.com/UrbanDiver/local-deepwiki-mcp): local privacy-focused MCP server for private-repo wiki generation, RAG Q&A, architecture health, HTML/PDF export, Mermaid diagrams, and interactive codemaps.
- [mcp-media-forge](https://github.com/PavelGuzenfeld/mcp-media-forge): MCP renderer for Mermaid, D2, Graphviz, Vega-Lite, self-contained HTML reports/pages, and HTML slide decks that agents can embed in technical documentation.

## Added in the 2026-07-01 Daily Refresh

- [academic-slides-skill](https://github.com/Rebeccca2000/academic-slides-skill): Claude Code skill for dense academic conference HTML decks, presenter scripts, and screenshot-based PowerPoint export with speaker notes.
- [PaperToSlides](https://github.com/jxtse/PaperToSlides): MinerU-backed academic PDF to PowerPoint workflow that preserves figures, tables, and images for research-group presentations.
- [viz-skills](https://github.com/silvere/viz-skills): Claude Code commands that analyze articles or concepts into logical relationship types and generate SVG infographics.
- [DeckForge](https://github.com/Whatsonyourmind/deckforge): API-first presentation engine and MCP surface that renders prompts or structured IR into PPTX or Google Slides decks with chart/theme discovery and QA checks.
- [slidev-deck-stack](https://github.com/astroicers/slidev-deck-stack): Claude Code skill/plugin for Slidev technical decks with Markdown/Vue, Mermaid/PlantUML, KaTeX, Chinese fonts, and PDF/PPTX/PNG/SPA export guidance.
- [Presentations.AI MCP Server](https://github.com/slidecraft-in/presentations-ai-mcp-server): official MCP endpoint for creating designed decks from topics, text, and PDF/DOCX/PPTX/TXT/Markdown files with PPTX/PDF/image/share/render exports.
- [md2html](https://github.com/ogermer/md2html): Claude Code skill that turns Markdown deck sources into standalone HTML web-viewer and print/PDF slide renderings.
- [MindRepo](https://github.com/NguyenVu04/mind-repo): open-source knowledge platform for document repositories, learning paths, AI-tutor Q&A, summaries, and mind-map-style learning experiences.
- [Mermaid Live MCP Server](https://github.com/TakanariShimbo/mermaid-live-mcp-server/blob/main/docs/README.md?plain=1): MCP server for AI assistants to create Mermaid diagrams, Mermaid Live URLs, and PNG/JPEG/WebP/SVG/PDF outputs.
- [Sideshow](https://github.com/modem-dev/sideshow): live visual surface for terminal agents to publish HTML, Markdown, diffs, terminal output, images, JSON trees, and Mermaid diagrams into a browser viewer.
- [google-slides-mcp](https://github.com/matteoantoci/google-slides-mcp): TypeScript MCP server for creating, reading, and modifying Google Slides presentations through the Google Slides API.
- [DocGem MCP](https://github.com/xpm-cmd/docgem-mcp): Claude Code MCP plugin that generates PowerPoint, Word, Excel, PDF, Mermaid, Gantt, Draw.io, HTML, Markdown, LaTeX, CSV, and JSON artifacts.
- [Marp Slide Creator](https://github.com/softaworks/agent-toolkit/blob/main/skills/marp-slide/README.md): Agent Toolkit skill for Marp decks with seven themes, image-layout patterns, and presentation-design quality checks.
- [marp-slides](https://github.com/robonuggets/marp-slides): Claude Code Marp skill with curated reference decks, SVG charts, dashboard components, dark/light themes, and PDF/PPTX/HTML export.
- [typst-claude-skill](https://github.com/ChanMeng666/typst-claude-skill): Claude Code skill for Typst PDFs, reports, academic papers, resumes, invoices, and presentation slides.

## Added in the 2026-07-03 Daily Refresh

- [academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill): Claude Skill for academic presentations, thesis defenses, seminar decks, and grant briefings with action titles, citation standards, and PptxGenJS slide patterns.
- [high-quality-slides](https://github.com/andyqiu847-ai/high-quality-slides): Claude Code skill for research-first, narrative-driven HTML decks with design-system gates and optional PPTX export through a companion pptx skill.
- [Presentation Skill](https://github.com/grapeot/presentation_skill): platform-agnostic AI-agent skill for image-generated decks with an HTML module fallback for editable or interactive presentations.
- [presentation-writing-claude-skill](https://github.com/marcusnelson/presentation-writing-claude-skill): Claude skill that turns notes, documents, spreadsheets, transcripts, and briefings into persuasive slide-by-slide narrative outlines with optional clean PPTX output.
- [mermaider](https://github.com/vtomilin/mermaider): MCP server that gives LLMs a reusable browser-backed Mermaid `validate_syntax` tool before committing or exporting diagrams.
- [mcp-grafana](https://github.com/grafana/mcp-grafana): official Grafana MCP server for dashboard, datasource, panel-query, snapshot, deeplink, and PNG-rendering workflows.

## Added in the 2026-07-04 Daily Refresh

- [slide-design-skill](https://github.com/SlideSpeak/slide-design-skill): SlideSpeak agent skill that derives visual style from a topic, brand URL, reference site, or moodboard and renders 1920x1080 HTML decks with charts, tables, and imagery.
- [html-slides](https://github.com/bluedusk/html-slides): agent skill for Claude Code, Gemini, Codex, and Copilot that creates HTML slide decks with speaker notes and can convert PPTX files into web slideshows.
- [pptx-mcp-live](https://github.com/ykarapazar/pptx-mcp-live): PowerPoint MCP server with cross-platform python-pptx tools plus Windows COM live automation for open decks, effects, transitions, and PDF/image export.
- [claude-skill-academic-ppt](https://github.com/PHY041/claude-skill-academic-ppt): Claude Code skill for academic defense PPTX decks from LaTeX, PDFs, or text, with figure generation, speaker notes, and Q&A preparation.
- [ppt-skills](https://github.com/danny0926/ppt-skills): Claude Code text-to-PPTX skill for hand-drawn Rough.js-style visual slides, Playwright rendering, and editable dual-layer PowerPoint output.
- [mermaid-mcp-server](https://github.com/peng-shawn/mermaid-mcp-server): MCP server that converts Mermaid diagram code into PNG or SVG files with theme and background controls.

## Added in the 2026-07-05 Daily Refresh

- [notebooklm-py](https://github.com/teng-lin/notebooklm-py): unofficial NotebookLM Python API, CLI, and agent skill for bulk source import, NotebookLM artifact generation, and local downloads of slide decks, infographics, mind maps, audio, video, tables, PDFs, PNGs, CSV, JSON, and Markdown.
- [Social Card Images for AI Agents](https://github.com/kostja94/social-cards-skills): agent skills for generating OG and Twitter/X card images through Satori/resvg layouts, AI or hybrid texture pipelines, visual styles, templates, and reusable social-card workflows.
- [gemini-infographic](https://github.com/charlie947/social-media-skills/blob/main/skills/gemini-infographic/SKILL.md): Claude social-media skill that turns source content, newsletters, blogs, or research notes into structured Gemini prompts for hand-drawn infographic outputs.
- [SlideSmith AI](https://github.com/SalmanSattar01/docweaver): local document-to-presentation generator for PDFs, Markdown, Word documents, and plain text with local AI backends and PPTX, PDF, or HTML export.
- [gemini-diagram-mcp](https://github.com/arunsanna/gemini-diagram-mcp): MCP server that uses Gemini image generation on Vertex AI to generate diagrams, charts, and visualizations with prompt preparation and iterative refinement.
- [MCP Visuals Server](https://github.com/harrybin/visuals-mcp): MCP server for displaying agent-produced tables, Recharts charts, image previews, master-detail views, hierarchical trees, custom lists, and exportable chart/table payloads.
- [HeyClaude](https://github.com/JSONbored/awesome-claude): file-backed, human-reviewed Claude workflow registry with agents, MCP servers, skills, commands, hooks, tools, templates, feeds, JSON exports, Raycast integration, and a read-only MCP package.

## Added in the 2026-09-05 Daily Refresh

- [Crewlyze](https://github.com/sowmiyan-s/crewlyze): CrewAI and FastAPI data analyst platform that turns CSV, Excel, and SQLite datasets into multi-agent profiling, custom charts, executive PDF reports, SQL workbenches, and optional Ollama-local analysis.
- [YMind](https://github.com/broccoli-97/xmind): Qt6 desktop mind-map editor and headless ymind-cli MCP server for turning Markdown or indented text into auto-laid-out mind maps with PNG, SVG, PDF, text, and Markdown export.
- [NotebookLM MCP Server](https://github.com/moodRobotics/notebooklm-mcp-server): MCP server for Gemini Notebook/NotebookLM source management, grounded answers, Deep Research import, notes, reports, podcasts, videos, quizzes, flashcards, and mind-map artifacts.
- [XMind Ultimate MCP Server](https://github.com/Genius-Cai/xmind-ultimate-mcp): Claude Code-oriented XMind MCP server for creating, reading, analyzing, translating, converting, exporting, and listing .xmind files from Markdown, text, JSON, CSV, or YAML.
- [Mind Map MCP Server by sawyer-shi](https://github.com/sawyer-shi/mind-map-mcp-server): Markdown-to-PNG mind-map MCP server with smart viewport sizing, HTTP or stdio transports, Docker deployment, local storage, and optional object-storage backends.
- [AI Data Analyst](https://github.com/MeghanaUllas20/ai-data-analyst): Streamlit analytics app that converts CSV uploads into profiling, narrative insights, Plotly visual labs, AutoML results, assistant interactions, and downloadable executive PDF summaries.
- [canva-monthly-report](https://github.com/davidecac/canva-monthly-report): Claude Code skill for recurring social-analytics monthly reports in Canva decks from Google Sheets, with table parsing, aggregation, Canva element mapping, and chart-value handoff.

## Added in the 2026-07-06 Daily Refresh

- [qiaomu-anything-to-notebooklm](https://github.com/joeseesun/qiaomu-anything-to-notebooklm): Claude Skill for importing WeChat articles, web pages, YouTube, PDFs, Markdown, and search queries into NotebookLM and driving Podcast, PPT, MindMap, Quiz, and related notebook artifacts.
- [guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill): Codex and Claude Code skill for polished single-file HTML slide decks, deck illustrations, social covers, and WebGL or low-power presentation runtimes with editorial-magazine and Swiss visual systems.
- [gpt-image2-ppt-skills](https://github.com/JuneYaooo/gpt-image2-ppt-skills): Claude Code, Codex, OpenClaw, and Hermes skill that uses OpenAI gpt-image-2 for image-first PPTX decks, reference PPTX layout cloning, bundled styles, and page retouching.
- [ppt-image-first](https://github.com/NyxTides/ppt-image-first): conversation-first image-backed PPT workflow skill for Codex, Claude Code, and Opencode CLI, moving from vague deck needs to content bases, style previews, locked plans, and PPTX delivery.
- [Skywork-Skills](https://github.com/SkyworkAI/Skywork-Skills): Skywork Agent Skills suite for AI office workflows including AI PPT, AI Document, AI Excel, AI Image, AI Search/DeepResearch, and AI Music across Claude Code, Codex CLI, and OpenClaw.
- [slide-deck-generator](https://github.com/code-on-sunday/slide-deck-generator): coding-agent skill for production-ready browser-based presentation decks with React, Vite, and Framer Motion from scripts, outlines, or presentation briefs.
- [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills): Chinese academic skill suite for paper-reading reports, academic PPT or Word documents, research writing, peer-review responses, scientific computing, and publication-grade charts.
- [mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw): MCP server and Claude Code skill for Excalidraw that lets agents create, edit, export, and live-sync hand-drawn diagrams through a local canvas bridge.

## Added in the 2026-07-07 Daily Refresh

- [mindmapio-mcp](https://github.com/MohGanji/mindmapio-mcp): MCP server and agent skill for turning research, plans, and conversations into mindmap.io maps with node editing, publishing, prompt execution, and auto-expansion.
- [mindmap-mcp-server](https://github.com/YuChenSSR/mindmap-mcp-server): MCP server that converts Markdown into interactive Markmap-style mind maps through pip, uvx, Docker, or HTML artifact workflows.
- [PresentationSkill-ClaudeCode](https://github.com/ZeroAlcoholic/PresentationSkill-ClaudeCode): Claude Code skill suite for source-backed research synthesis, dense HTML presentation decks, and print-quality posters through an HTML plus Playwright pipeline.
- [che-pptx-mcp](https://github.com/PsychQuant/che-pptx-mcp): Swift-native PowerPoint MCP server for creating, reading, editing, and exporting PPTX files without requiring PowerPoint.
- [diagrams-mcp](https://github.com/ByteOverDev/diagrams-mcp): MCP server for hosted or local architecture diagrams, flowcharts, sequence diagrams, Mermaid, and PlantUML rendering.
- [diagramzu-mcp](https://github.com/yenchieh/diagramzu-mcp): diagramzu.ai MCP server for creating, updating, analyzing, versioning, and sharing Mermaid diagrams in a team Space.
- [whiteboard](https://github.com/kamiazya/whiteboard): Excalidraw-based collaborative whiteboard plugin and MCP server for Codex, Claude Code, and Gemini agents to draw, annotate, persist, and export visual explanations.

## Added in the 2026-07-09 Daily Refresh

- [Infographic Agent](https://github.com/ryanbaumann/infographic-agent): browser app and portable agent skill that turns PDFs, URLs, CSV/spreadsheets, images, text, or topics into Gemini-assisted infographic drafts with refinement and PNG export.
- [slide-maker](https://github.com/addsumtech/slides_maker): Codex and Claude Code deck-maker that reads papers, repos, documents, data, or topics and ships source-traced, critic-reviewed native PPTX decks.
- [revealjs-skill](https://github.com/ryanbbrown/revealjs-skill): Claude Code plugin and skill for Reveal.js HTML presentations with themes, Chart.js visuals, speaker notes, overflow checks, screenshots, and PDF export.
- [printable-docs-skill](https://github.com/sam33339999/printable-docs-skill): Claude Code skill and template system for Chinese A4 HTML documents, printable PDFs, slides, study sheets, and embeddable SVG infographic modules.
- [tufte-claude-skill](https://github.com/aref-vc/tufte-claude-skill): Claude Code chart and dashboard skill that applies Tufte-style quantitative-visual rules to charts, KPI tiles, small multiples, tables, and infographics.
- [Obsidian Visual Skills Pack](https://github.com/axtonliu/axton-obsidian-visual-skills): Claude Code visual skills for generating Obsidian Canvas, Excalidraw, and Mermaid diagrams from text.
- [Mermaid PowerPoint Add-in](https://github.com/accionlabs/mermaid-powerpoint-addin): PowerPoint add-in for writing, previewing, inserting, and re-editing Mermaid diagrams inside slide decks.
- [drawio-skill](https://github.com/Agents365-ai/drawio-skill): agent skill for natural-language, Mermaid, codebase, IaC, SQL, and sequence-spec inputs to editable draw.io diagrams with PNG/SVG/PDF/JPG export.

## Added in the 2026-07-20 Daily Refresh

- [NodeSlide](https://github.com/HomenShum/NodeSlide): reviewable deck-as-code app that turns prompts, structured briefs, or raw data into typed DeckSpec presentations with cited agent proposals, editable charts, HTML publishing, and PowerPoint export.
- [BriefPress](https://github.com/liustack/briefpress): CLI and Agent Skill for deterministic Playwright/Chromium capture of local HTML into high-DPI PNG visual briefs, dashboards, reports, and infographics.
- [Lutrin](https://github.com/julien-riel/lutrin): Markdown deck compiler, VS Code/Obsidian workflow, and agent skill that infers layouts, validates overflow, and exports editable PowerPoint or standalone HTML presenter pages.
- [powerpoint-mcp](https://github.com/juanocampo400/powerpoint-mcp): lightweight local MCP server that creates and edits PowerPoint files cross-platform through python-pptx without external API calls or COM automation.
- [MCP Chart Server](https://github.com/KamranBiglari/mcp-server-chart): TypeScript MCP server and hosted HTTP/SSE endpoint for generating validated business, statistical, financial, gauge, sparkline, and Sankey charts from structured data.

## Added in the 2026-07-21 Daily Refresh

- [Report Skills](https://github.com/dashaworks/report-skills): Claude Code and Codex skill bundle for publishing agent-made research, proposals, status reports, client pages, and slide decks as live tracked ReportRoom documents.
- [CREPE](https://github.com/mariolpantunes/crepe-mcp): Compile, Research, Export, Presentation Engine MCP server for drafting Pandoc Markdown decks, compiling Beamer PDF or PowerPoint, rendering PNG validation frames, and researching via Semantic Scholar, Wikipedia, and the web.
- [Knossos MCP](https://github.com/AraneaDev/Knossos-MCP): local-first architecture-intelligence MCP and CLI that scans PHP, TypeScript/JavaScript, and Python repositories into evidence-backed graphs with Mermaid/PlantUML diagram export.
- [media-gen-mcp](https://github.com/wangdong233/media-gen-mcp): all-in-one Claude Code image MCP for image/video generation, OCR, table/chart recognition, architecture diagrams, data charts, social cards, QR codes, formulas, and local render capture.
- [excalidraw-skill-pack](https://github.com/isatimur/excalidraw-skill-pack): agent-agnostic Excalidraw methodology, theme, renderer, installer, and MCP package for producing argument-quality editable diagrams with book-grade examples.
- [Capci MCP](https://github.com/vishal-bulbule/capci-mcp): hosted text-to-diagram MCP server for prompt-generated architecture, flowchart, sequence, ER, class, mind map, Gantt, chart, social post, and animated GIF artifacts.

## Added in the 2026-07-22 Daily Refresh

- [zifeiyu-ppt-skill](https://github.com/ye4wzp/zifeiyu-ppt-skill): Agent Skill for design-locked HTML slide decks with registered layouts, deterministic editable PPTX export, PDF and PNG delivery, speaker mode, and Playwright quality gates.
- [slides-from-video](https://github.com/guoxiaojiang/slides-from-video): Claude Code skill and CLI for extracting slide regions from lecture or conference videos, de-duplicating pages with OCR and perceptual hashes, and emitting a clean PDF deck.
- [claude-code-deck-skill](https://github.com/Jhonzw/claude-code-deck-skill): Claude Code skill and python-pptx toolkit for turning DOCX, PDF, Markdown, or pasted text into executive-grade native editable PowerPoint decks with visual QA.
- [animated-diagram](https://github.com/mkierin/animated-diagram): Claude Code skill and template for turning static infographic ideas into animated, interactive 16:9 HTML diagram pages with presenter-stepped beats.
- [deckproof-mcp](https://github.com/OwnOptic/deckproof-mcp): local MCP server that creates, validates, audits, and repairs PowerPoint files against OOXML/ECMA-376 while preserving existing templates and themes.
- [Muse](https://github.com/edheltzel/Muse): agent skill that turns dense agent output into browser-native pages for architecture diagrams, visual plans, diff reviews, project recaps, slide decks, and MDX reviews.
- [vibe-diagram](https://github.com/imchenway/vibe-diagram): host-neutral agent skill and Codex plugin source for producing polished self-contained HTML diagrams with offline checks and reusable templates.
- [tech-diagram](https://github.com/k0tter/tech-diagram): Agent Skill that converts JSON grid specs into validated draw.io diagrams for cloud architectures, ER models, UML classes, and flowcharts.
- [HTML Express](https://github.com/zjp1997720/html-express): Zhijian Agent Skill for turning dense research, comparisons, checklists, timelines, dashboards, decision pages, and visual summaries into self-contained HTML reports.
- [remotion-motion-graphics-skill](https://github.com/liamrjohnston30/remotion-motion-graphics-skill): Agent Skills for producing Remotion motion-graphics clips from scripts or product ideas, including kinetic text, AI workflow diagrams, UI mockups, and editor-ready renders.

## Added in the 2026-07-24 Daily Refresh

- [DecipherIt](https://github.com/mtwn105/decipher-research-agent): NotebookLM-style research assistant for turning documents, URLs, topics, and manual text into source-grounded notebooks, summaries, Q&A, audio overviews, generated FAQs, and visual mind maps.
- [getihu-p2h2p](https://github.com/Allenfang2026/getihu-p2h2p): Claude Code orchestration skill that rebuilds existing decks or rough prompts through a PPT to HTML to PPT pipeline with editable HTML previews and PPTX QA checkpoints.
- [Talksmith](https://github.com/veigap/talksmith): presenter workflow that preserves sources in a subject repository, drafts thesis-first Markdown outlines, and projects them into self-contained Reveal.js decks or optional PowerPoint exports.
- [skill_doc2ppt](https://github.com/ibadbasit/skill_doc2ppt): Windows document-to-slide utility and skill package for converting Word or Markdown documents into Claude-style HTML slides or editable PowerPoint files.
- [ppt-agent-skill](https://github.com/Akxan/ppt-agent-skill): Claude Code skill for one-prompt deck generation with 26 visual styles, chart patterns, HTML-first rendering, and editable PPTX export.
- [slide-creator](https://github.com/kaisersong/slide-creator): Claude Code and OpenClaw skill for validated BRIEF.json to zero-dependency HTML presentation workflows with style demos, presenter controls, PDF export, and inline editing.
- [AI-Report-Generator](https://github.com/archanags001/AI-Report-Generator): LangGraph multi-agent analyst that profiles CSVs, plans visualizations, generates charts and insights, drafts reports, and exports PDF from a Streamlit app.
- [PedroReports](https://github.com/bobinsingh/PedroReports-LLM-Powered-Report-Tool): FastAPI and React report tool for CSV upload, Gemini-backed analysis, statistical summaries, visualizations, and generated PDF reports.
- [NodeSecure Report](https://github.com/NodeSecure/report): NodeSecure scanner-based report generator for visualizing repository and package security/quality issues over time in HTML and PDF.
- [awesome-claude-design](https://github.com/rohitg00/awesome-claude-design): Claude Design ecosystem index for DESIGN.md prompts, aesthetic families, recipes, skills, video teardowns, screenshots, and visual references.

## Added in the 2026-07-26 Daily Refresh

- [NotebookLM CLI & MCP Server](https://github.com/jacob-bd/notebooklm-mcp-cli): CLI, MCP server, and agent-skill package for controlling Google NotebookLM, adding sources, generating podcasts, slide decks, infographics, mind maps, reports, tables, quizzes, and downloading artifacts.
- [notebooklm-claude-workflows](https://github.com/CreatmanCEO/notebooklm-claude-workflows): Claude Code slash-command workflows on top of notebooklm-mcp-cli for repeatable research, YouTube analysis, tech-doc notebooks, Telegram imports, analytics reports, and NotebookLM artifacts.
- [Journalism agent skills](https://github.com/jamditis/claude-skills-journalism): journalism, media, and academic skill suite with PDF playground/design skills for reports, proposals, one-pagers, newsletters, slides, visual explainers, KPI dashboards, and video-analysis dashboards.
- [LaTeX Document Skill](https://github.com/ndpvt-web/latex-document-skill): Claude Code skill for OCR-backed LaTeX document generation, chart scripts, TikZ/Mermaid support, mail merge, PDF form filling, and compiled PDF/PNG previews.
- [Academic Slides](https://github.com/rkdud007/academic-slides): Claude Code skill for publication-quality academic HTML presentations with Beamer-inspired themes, theorem environments, KaTeX equations, progressive disclosure, and optional PowerPoint conversion.
- [AI Research SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs): Orchestra Research skill library for AI research agents across literature survey, ideation, experiments, paper writing, artifact creation, plotting, and demo/system-diagram documentation.
- [Claude-Skills](https://github.com/borghei/Claude-Skills): large cross-domain skill library and installer covering product-management reports, board updates, markdown-to-HTML publishing, document workflows, data analytics, research, and MCP-callable pipelines.
- [design-agent-skills](https://github.com/podo/design-agent-skills): curated design-skill catalogue and installer for agent workflows across UI craft, motion, Figma, data visualization, presentations, diagrams, PM, content design, and research.
- [awesome-claude-connectors](https://github.com/rdmgator12/awesome-claude-connectors): Claude connector and MCP directory with visual-content, presentation, chart-rendering, file, research, dashboard, and document-export integration coverage.

## Added in the 2026-07-27 Daily Refresh

Update on 2026-07-27: refreshed agent-native deck studios, source-first PowerPoint skills, Mermaid-to-editable-PPTX utilities, local-first deck formats, Figma canvas-writing MCPs, work-agent document stages, and live intelligence dashboard/report MCPs from official GitHub repositories, project pages, README evidence, release metadata, and GitHub metadata. This pass added Codex Slides, presentation-skill, diagram-pptx, deck, Bento, Talk to Figma MCP, Danmo Work, and World Intelligence MCP Server.

- [Codex Slides](https://github.com/nexu-io/codex-slides): open-source AI slide studio inside Codex for prompt/repo/file-to-deck workflows with visible research, outline, style, render, edit, present, and PPTX/PDF export stages.
- [presentation-skill](https://github.com/siril9/presentation-skill): Codex skill/plugin for editable PowerPoint decks from source JSON, style routing, native chart/table/flow variants, workspace rebuilds, and QA loops.
- [diagram-pptx](https://github.com/sci-gen/diagram-pptx): pure-Python Mermaid compiler that renders editable native PowerPoint shapes/connectors/text and optional SVG/PNG/JPEG exports.
- [deck](https://github.com/k1LoW/deck): Markdown-to-Google-Slides utility for continuous deck building, theme reuse, and OAuth or service-account automation.
- [Bento](https://github.com/nyblnet/bento): local-first single-file office suite where each HTML deck carries its own editor, presenter, charts, animations, PDF export, and agent-editable plaintext JSON.
- [Talk to Figma MCP](https://github.com/grab/cursor-talk-to-figma-mcp): MCP server and Figma plugin for AI agents to read, create, and modify real Figma designs through a local WebSocket bridge.
- [Danmo Work](https://github.com/danmo-ai/danmo-work): self-hosted work-agent workspace with a document stage for docs, slides, sheets, and previews plus MCP connectors, memory, table store, IM surfaces, and replayable tool trails.
- [World Intelligence MCP Server](https://github.com/marc-shade/world-intel-mcp): real-time global-intelligence MCP with market, filing, disaster, conflict, cyber, climate, news, and geospatial tools plus a Leaflet dashboard, situation briefs, vector search, and PDF/HTML reports.

## Added in the 2026-07-31 Daily Refresh

Update on 2026-07-31: refreshed local Claude Design-style skills, prompt-to-artifact design workspaces, Azure architecture diagram tooling, deterministic PDF generation, PDF extraction MCP support, data-to-report skills, search-to-slide/mind-map skills, chart MCP servers, diagnostic-report MCP workflows, and all-in-one content generation skills from official GitHub repositories, product pages, README evidence, and GitHub metadata. This pass added baoyu-design, Open CoDesign, Azure Architecture Diagram Builder, Emboss, StudyBros, pdf-mcp, data-analysis-skill, Felo AI CLI and Skills, Highcharts MCP Server, Predictive Maintenance MCP, and AnyGen Suite Skill. The targeted scraper ran only against these new records; author-blog/tracking links, a contributing guide, and a generic Open Graph image were scrubbed from the pdf-mcp research record before merging.

- [baoyu-design](https://github.com/JimLiu/baoyu-design): portable Agent Skill for running a Claude Design-style local workflow in Cursor, Claude Code, Codex, and other file-capable agents to produce self-contained HTML prototypes, dashboards, wireframes, landing pages, mobile apps, and decks.
- [Open CoDesign](https://github.com/OpenCoworkAI/open-codesign): local-first desktop app and Claude Design alternative that turns prompts into prototypes, slide decks, marketing assets, HTML, PDF, PPTX, ZIP, and Markdown with BYOK or imported Claude Code/Codex provider configs.
- [Azure Architecture Diagram Builder](https://github.com/Arturo-Quiroga-MSFT/azure-architecture-diagram-builder): AI-powered Azure architecture design app and MCP server for editable topology diagrams, whiteboard-style blueprint diagrams, cost estimates, Well-Architected checks, deployment guides, and IaC outputs.
- [Emboss](https://github.com/GGChamp85/Emboss): pure-Python document engine and optional MCP workflow for deterministic, accessible, print-ready PDFs from declarative specs, Markdown, or LLM-generated structure, including tables, charts, SVG, diagrams, embedded data, and diff/review loops.
- [StudyBros](https://github.com/Kirneill/StudyBros): MCP server and web app that ingests learning materials and generates flashcards, quizzes, practice tests, summaries, mastery tracking, and JSON/Anki/Markdown exports.
- [pdf-mcp](https://github.com/jztan/pdf-mcp): MCP server for large-PDF search, page reading, OCR, table/image extraction, chart-data extraction, rendered pages, corpus search, SQLite caching, and hidden-text trust flags.
- [data-analysis-skill](https://github.com/dongzhang84/data-analysis-skill): Claude Code skill for CSV/Excel analysis that produces narrative HTML reports, interactive charts, expert-synthesized findings, structured data profiles, and PowerPoint decks.
- [Felo AI CLI and Skills](https://github.com/Felo-Inc/felo-skills): CLI and Claude Code skill suite for real-time search, web fetch, YouTube subtitles, X search, style libraries, prompt/file-to-PPT generation, mind maps, landing pages, and API-backed research.
- [Highcharts MCP Server](https://github.com/hasnaintypes/highchart-mcp-server): MCP server exposing Highcharts chart generation with schema validation, natural-language chart creation, deployment options, and PNG/SVG/PDF/interactive-HTML export.
- [Predictive Maintenance MCP](https://github.com/LGDiMaggio/predictive-maintenance-mcp): predictive-maintenance MCP server and Claude Code plugin for vibration CSV analysis, bearing-fault classification, risk/RUL estimates, evidence, charts, and diagnostic reports.
- [AnyGen Suite Skill](https://github.com/AnyGenIO/anygen-suite-skill): all-in-one OpenClaw/Claude Code/Cursor skill that brokers PPT, DOCX, diagram, storybook, data visualization, deep-research, website, finance-report, and design-image generation through AnyGen.

## Added in the 2026-08-18 Daily Refresh

Update on 2026-08-18: refreshed source-backed deck, diagram, infographic, and dashboard/report tooling from official GitHub repositories, README/skill evidence, and GitHub metadata. This pass added DCC MCP PowerPoint, Diagram Builder, Reference HTML PPTX Skills, Hand-drawn Infographic Restyler, Jira OKR Dashboard MCP, Oracle FDI ADW AI Dashboard MCP, and High-Density Infographic Skill.

- [DCC MCP PowerPoint](https://github.com/dcc-mcp/dcc-mcp-powerpoint): DCC-MCP PowerPoint layer for deck IR generation, slide composition, patch edits, semantic layers, plugin execution, COM rendering, previews, and validation.
- [Diagram Builder](https://github.com/mcp-use/mcp-diagram-builder): Mermaid-powered MCP App for live chat-rendered flowcharts, sequence diagrams, class diagrams, ER diagrams, mind maps, timelines, and iterative diagram edits.
- [Reference HTML PPTX Skills](https://github.com/TimekeeperXY/reference-html-pptx-skill): paired Codex skills for reference-driven HTML slide design and structurally editable PPTX export with screenshot and overflow QA.
- [Hand-drawn Infographic Restyler](https://github.com/layyyback/handdrawn-infographic-skill/blob/main/restyle-handdrawn-infographic/SKILL.md?plain=1): Codex/Claude skill for restyling existing infographic, slide-like, diagram, comparison, or cover images into a hand-drawn editorial system while preserving text and relationships.
- [Jira OKR Dashboard MCP](https://github.com/GuruR-prog/jira-okr-dashboard-mcp): Jira-over-MCP toolkit with multi-workspace React dashboard, AI summaries, issue/progress tools, and static OKR report generation.
- [Oracle FDI ADW AI Dashboard MCP](https://github.com/pareshbhangale/oracle-fdi-adw-ai-dashboard-mcp): governed Oracle FDI/ADW reporting MCP with read-only SQL approvals, reusable join maps, static dashboard generation, and CSV/JSON exports.
- [High-Density Infographic Skill](https://github.com/AAAAAAAJ/infographic-skill): OpenClaw, Claude Code, and Codex skill for topic or brief to high-density information graphics with ten styles and 2K/4K output options.

## Added in the 2026-09-14 Daily Refresh

Update on 2026-09-14: refreshed source-backed agent dashboard, README visualization, dashboard-theme, and Mermaid/codebase diagram tooling from official GitHub repositories, project pages, README evidence, and current GitHub metadata. This pass added ADHDev, KinetAios, README Showcase, hermes-web-themes, Mermaid Project Diagram MCP, and Mermaid MCP Server by zhouhui. The targeted scraper ran only against these six records and QR/payment/community images from one Mermaid README were scrubbed before merging.

- [ADHDev](https://github.com/vilmire/adhdev): self-hosted browser/phone control plane for launching, watching, approving, steering, and landing coding-agent sessions across isolated worktrees.
- [KinetAios](https://github.com/phinn/KinetAios): local-first desktop dashboard for Claude Code, Codex, Direct ReAct, and DeepSeek Harness with session history, token/cost dashboards, memory graph visualization, screenshots, plugins, and video tools.
- [README Showcase](https://github.com/Acfufu/readme-showcase): Codex, Claude Code, and OpenCode skill for evidence-backed README redesigns with validated local preview assets, diagrams, screenshots, and fingerprints.
- [hermes-web-themes](https://github.com/bchop-studio/hermes-web-themes): 101-theme YAML pack and converter for Hermes Agent web dashboards, including preview assets and reusable palette/layout tokens.
- [Mermaid Project Diagram MCP](https://github.com/GittyBurstein/mermaid-mcp-server): MCP server for reading local or GitHub repositories, generating Mermaid project diagrams, rendering via Kroki, and saving PNG outputs.
- [Mermaid MCP Server by zhouhui](https://github.com/wwwzhouhui/mermaid_mcp_server): Python MCP server for Mermaid-to-PNG/JPG/SVG/PDF conversion with validation, themes, built-in examples, and stdio/SSE transports.

## Added in the 2026-09-17 Daily Refresh

Update on 2026-09-17: refreshed source-backed agent diagram, HTML artifact, scientific figure, database-chart, dependency-map, and serverless rendering utilities from official GitHub repositories, project pages, README evidence, and current GitHub metadata. This pass added Archify, HTML Anything, Effective HTML, Scientific Figure Library, MCP Vega, OraViz MCP, Mellos Mapping, and plot-mcp-worker. The targeted scraper ran only against these eight records; the npm homepage for Mellos Mapping returned HTTP 403, so the research cache keeps official GitHub README/docs evidence for that record.

- [Archify](https://github.com/tt-a1i/archify): agent skill and deterministic renderer for typed JSON IR to self-contained HTML/SVG architecture, workflow, sequence, data-flow, and lifecycle diagrams with PNG/SVG/WebM export.
- [HTML Anything](https://github.com/nexu-io/html-anything): local-first agentic HTML editor with 75 skill templates for magazine articles, decks, posters, data reports, prototypes, cards, and Hyperframes video/storyboards.
- [Effective HTML](https://github.com/plannotator/effective-html): focused agent skill collection for useful self-contained HTML artifacts, including reports, presentations, wireframes, prototypes, implementation plans, timelines, and diagrams.
- [Scientific Figure Library](https://github.com/xuzhougeng/ScientificFigureLibrary): local-first MCP server and MCP App for importing, reviewing, publishing, searching, previewing, and materializing exact scientific figure templates.
- [MCP Vega](https://github.com/andreipirone/mcp-vega): read-only PostgreSQL MCP server that inspects schemas, runs bounded SELECT queries, and returns Vega-Lite specs for common analytical charts.
- [OraViz MCP](https://github.com/jasperan/oraviz-mcp): visualization-first Oracle AI Database MCP server that profiles tables and renders read-only SQL result sets into PNG bar, line, area, scatter, pie, histogram, and vector charts.
- [Mellos Mapping](https://github.com/GuangminJu/mellos-mapping): MCP server and terminal pane for live layered dependency maps that agents declare, update, and light up while implementation layers are built and verified.
- [plot-mcp-worker](https://github.com/lingion/plot-mcp-worker): Cloudflare Worker MCP chart renderer for PNG/SVG function plots, data charts, subplot grids, STEM diagrams, circuits, 3D geometry, and Venn diagrams from JSON calls.

## Added in the 2026-09-21 Daily Refresh

Update on 2026-09-21: refreshed source-backed presentation-agent, deck API/MCP, and commercial AI slide surfaces from official product/help/update pages and captured official examples, docs, and media evidence where pages were fetchable. This pass added Claude Slides and Docs, Genspark AI Slides, Pitch MCP and API, Plus AI, and Prezi AI. The targeted scraper ran only against these five records; logged-in or app-gated homepages that returned HTTP 403 remain recorded as failed fetched sources while the public official help/product/update pages provide the usable evidence.

- [Claude Slides and Docs](https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them): Claude artifact tools for editable decks, documents, dashboards, designs, and small interactive tools from conversation context, with live edits, share links, presentation mode, and PowerPoint/PDF export.
- [Genspark AI Slides](https://www.genspark.ai/help/ai-slides): Genspark workspace flow for researching, generating, and designing slide decks from prompts with PDF, PPTX, and Google Slides export paths.
- [Pitch MCP and API](https://pitch.com/whats-new/introducing-pitch-mcp-and-api): Pitch agent/API/MCP surface for turning call notes or CRM records into polished decks, editing the current slide, and triggering deck delivery from external workflows.
- [Plus AI](https://plusai.com/): PowerPoint and Google Slides assistant for prompt/file-to-deck generation, slide rewriting, formatting remix, layouts, images, icons, charts, and tables.
- [Prezi AI](https://prezi.com/): AI-assisted presentation platform for prompt drafting, deck/document imports, restyling, audience interaction, share links, and narrated video or podcast reuse.

## Early Market Read

- Presentation generation is moving from prompt-to-slides toward editable native PPTX with templates, speaker notes, and proof/repair loops.
- Paper and document workflows are becoming "artifact multiplexers": one source can produce graphical abstracts, posters, reports, web explainers, courses, decks, and scripts.
- Agent skills are becoming the strongest packaging format for repeatable office and diagram workflows.
- Research-report tools are converging on evidence tables, citation grounding, paper screening, and customizable report scope.
- Literature-map tools are still mostly productized websites rather than agent skills, but they are central to making research understandable visually.
- PDF/document extraction is a substrate category: without layout, figure, table, citation, and section recovery, downstream visuals become shallow.
- Codebase visualization has two modes: instant public repository maps and deeper local/self-hosted code knowledge graphs for agents.
- Mermaid remains the most common diagram target because LLMs can write it and tools can validate/render it.
- Data visualization agents are strongest when they combine chart generation with executable analysis and provenance.
- Programmatic video is emerging as a neighboring output surface: the most relevant projects keep the video reproducible through HTML, JSON timelines, templates, logs, or agent-visible render commands rather than only calling black-box video models.

## Gaps for the Next Pass

- Run deeper GitHub code search for `SKILL.md` files that mention `paper`, `poster`, `graphical abstract`, `infographic`, `report`, `web`, `course`, `pptx`, `mermaid`, `diagram`, `slides`, `deck`, and `visualization`.
- Try the highest-signal tools on the same benchmark inputs: one paper PDF/arXiv URL, one long business report, one GitHub repo, one CSV, one architecture prompt.
- Add columns for output editability, local/self-hosted support, agent interface, and artifact verification.
- Verify commercial pricing/API/export claims because these change quickly.
