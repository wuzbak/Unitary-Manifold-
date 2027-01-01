import gradio as gr
from space_core.repository_source import (
    RepositorySourceError,
    load_repository_source,
    render_product_catalog_html,
    render_status_html,
    render_unavailable_html,
)


custom_css = """
:root { --az-bg: #0B0F13; --az-panel: #111820; --az-amber: #FF9F00; --az-teal: #4DD0E1; --az-text: #E0E0E0; --az-muted: #8B949E; --az-border: #1F2933; }
.gradio-container { background: var(--az-bg) !important; color: var(--az-text) !important; font-family: 'Inter', system-ui, sans-serif !important; }
.gradio-container h1, .gradio-container h2, .gradio-container h3 { font-family: 'JetBrains Mono', monospace !important; color: var(--az-amber) !important; }
.gradio-container .gr-block { background: var(--az-panel) !important; border: 1px solid var(--az-border) !important; border-radius: 0 !important; }
.gradio-container .gr-button-primary { background: var(--az-amber) !important; color: var(--az-bg) !important; border: none !important; border-radius: 0 !important; font-family: 'JetBrains Mono', monospace !important; text-transform: uppercase !important; }
.gradio-container .gr-button-primary:hover { background: var(--az-teal) !important; }
"""

def get_repository_views():
    try:
        source = load_repository_source()
    except RepositorySourceError as exc:
        unavailable = render_unavailable_html(exc)
        return unavailable, unavailable
    return render_status_html(source), render_product_catalog_html(source)

with gr.Blocks(css=custom_css, title="AxiomZero — Unitary Manifold Framework") as app:
    gr.HTML("""
    <div style="text-align:center;padding:3rem 0;border-bottom:2px solid #FF9F00;margin-bottom:2rem;">
      <h1 style="font-size:3rem;color:#FF9F00 !important;font-family:'JetBrains Mono',monospace !important;margin:0;">AXIOMZERO</h1>
      <div style="color:#4DD0E1;font-family:'JetBrains Mono',monospace;font-size:0.9rem;letter-spacing:0.15em;margin-top:0.5rem;">TECHNOLOGIES & CONSULTING, SPC</div>
      <div style="color:#8B949E;font-size:0.8rem;margin-top:0.5rem;">UNITARY MANIFOLD FRAMEWORK</div>
    </div>
    """)
    
    status = gr.HTML()
    refresh = gr.Button("REFRESH MONOREPO SOURCE", variant="primary")
    
    with gr.Tabs():
        with gr.Tab("MISSION"):
            gr.HTML("""
            <div style="color:#E0E0E0;line-height:1.8;max-width:800px;margin:0 auto;">
              <h2 style="color:#FF9F00;">Mission</h2>
              <p>AxiomZero Technologies & Consulting, SPC is a Washington State Social Purpose Corporation
              advancing a speculative 5D Kaluza-Klein research framework. Its scientific claims, open
              obligations and falsifiers are maintained in the repository; internal consistency is not
              external confirmation.</p>
              <h3 style="color:#4DD0E1;">Dual Mandate</h3>
              <ul>
                <li><strong>Empower the admin</strong> — tools, governance, automation</li>
                <li><strong>Empower the public</strong> — meaningful tools and understanding</li>
              </ul>
              <h3 style="color:#4DD0E1;">Ethical Stance</h3>
              <p>Pro-humanity and pro-individual. Willing to be abrasive or subversive toward institutions,
              governments, or corporate entities that harm or diminish humanity and human rights.</p>
              <h3 style="color:#4DD0E1;">Governance</h3>
              <p>The Unitary Pentad is a governance framework with its own roles and obligations.
              The webspace braid and repository implementations are distinct systems; shared names
              do not establish equivalent authority or runtime behavior.</p>
            </div>
            """)
        
        with gr.Tab("FRAMEWORK"):
            gr.HTML("""
            <div style="color:#E0E0E0;line-height:1.8;max-width:800px;margin:0 auto;">
              <h2 style="color:#FF9F00;">Unitary Manifold Framework</h2>
              <p>The 5D Kaluza-Klein metric G_AB packages g_\u03bc\u03bd (4D gravity), B_\u03bc (gauge field), and \u03c6 (radion).</p>
              <h3 style="color:#4DD0E1;">Current source of record</h3>
              <p>Claim-specific standing, derivation limits and open tensions are tracked in
              <a href="https://github.com/wuzbak/Unitary-Manifold-/blob/main/docs/TRUTH_LAYER.md">the truth layer</a>,
              <a href="https://github.com/wuzbak/Unitary-Manifold-/blob/main/FALLIBILITY.md">FALLIBILITY.md</a>
              and the <a href="https://github.com/wuzbak/Unitary-Manifold-/blob/main/docs/CLAIM_MASTER_BOARD.md">claim board</a>.
              The repository status panel is pinned to one repository commit.</p>
              <h3 style="color:#4DD0E1;">Epistemic Status</h3>
              <p>Foundational derivations and independent CMB normalization remain open.
              External empirical confirmation pending.</p>
              <h3 style="color:#4DD0E1;">Open Tensions</h3>
              <p>Use the current, source-linked <a href="https://github.com/wuzbak/Unitary-Manifold-/blob/main/docs/CLAIM_MASTER_BOARD.md">claim board</a>
              and <a href="https://github.com/wuzbak/Unitary-Manifold-/blob/main/docs/TRUTH_LAYER.md">truth layer</a>;
              this Space does not maintain a second, hardcoded scientific status.</p>
            </div>
            """)
        
        with gr.Tab("PRODUCTS"):
            products = gr.HTML()
        
        with gr.Tab("LITERATURE"):
            gr.HTML("""
            <div style="color:#E0E0E0;line-height:1.8;max-width:800px;margin:0 auto;">
              <h2 style="color:#FF9F00;">PsiCat Literature</h2>
              <p>49 books and 352 articles in the AxiomZero library.</p>
              <h3 style="color:#4DD0E1;">Key Works</h3>
              <ul>
                <li><strong>Book 25</strong> — Honest Machine (claims as obligations, uncertainty as data)</li>
                <li><strong>Book 26</strong> — Iron Cage (incarceration as poverty filter)</li>
                <li><strong>Book 27</strong> — Names Without Cages (dignity as starting condition)</li>
                <li><strong>Book 29</strong> — First Address (three layers: capability, governance, character)</li>
                <li><strong>Book 38</strong> — Theory of Everything and Everyone (honest scale)</li>
                <li><strong>Book 46</strong> — Moral Injury (conscience as the deepest wound)</li>
                <li><strong>Book 48</strong> — Corporations Rule the World (concentration = command inequality)</li>
              </ul>
              <p style="color:#8B949E;font-size:0.85rem;">Full library at <a href="https://github.com/wuzbak/Unitary-Manifold-/tree/main/7-OUTREACH" style="color:#FF9F00;">github.com/wuzbak/Unitary-Manifold-/7-OUTREACH</a></p>
            </div>
            """)

    refresh.click(get_repository_views, [], [status, products])
    app.load(get_repository_views, [], [status, products])

if __name__ == "__main__":
    app.launch(server_name="0.0.0.0", server_port=7860, share=False, show_error=True)
