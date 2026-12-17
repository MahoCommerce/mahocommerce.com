---
description: "Browse the Maho Marketplace: open-source, community-maintained modules for payments, SEO, security, localization, marketing and developer tools."
---

# Maho Marketplace

Discover and install powerful modules to enhance your Maho store. All modules are open source and community-maintained.

<style>
/* Hide sidebars on desktop only: below 76.25em the primary sidebar is the mobile drawer menu */
@media screen and (min-width: 76.25em) {
    .md-sidebar.md-sidebar--primary {display: none}
}
@media screen and (min-width: 60em) {
    .md-sidebar.md-sidebar--secondary {display: none}
}

.app-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
    gap: 24px;
    margin-top: 24px;
}

.app-card {
    background: var(--md-code-bg-color);
    border: 1px solid var(--md-default-fg-color--lightest);
    border-radius: 8px;
    padding: 20px;
    transition: transform 0.2s, box-shadow 0.2s;
    position: relative;
    display: flex;
    flex-direction: column;
}

.app-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.app-category {
    width: fit-content;
    background: transparent;
    color: #858a11;
    border: 1px solid #ADB41A;
    padding: 1px 8px;
    border-radius: 8px;
    font-size: 0.8em;
}

.app-title {
    font-size: 1.2em;
    font-weight: 600;
    margin: 5px 0 5px 0 !important;
    color: var(--md-default-fg-color);
}

.app-description {
    color: var(--md-default-fg-color--light);
    font-size: 0.95em;
    line-height: 1.5;
    margin: 0;
}

.app-footer {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    margin-top: auto;
    padding-top: 16px;
}

.app-actions {
    display: flex;
    gap: 12px;
    flex-shrink: 0;
}

.app-button {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 12px;
    border-radius: 6px;
    text-decoration: none !important;
    font-weight: 500;
    font-size: 0.9em;
    transition: all 0.2s;
    border: none;
    cursor: pointer;
    font-family: inherit;
}

.app-button-primary {
    background: #ADB41A;
    color: white !important;
    text-decoration: none;
}

.app-button-primary:hover {
    background: #9ca319;
    color: white !important;
    text-decoration: none;
}

.category-filter {
    margin: 24px 0;
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
}

.category-btn {
    padding: 8px 16px;
    border: 1px solid var(--md-default-fg-color--lightest);
    border-radius: 20px;
    background: var(--md-code-bg-color);
    cursor: pointer;
    transition: all 0.2s;
    font-size: 0.9em;
}

.category-btn:hover {
    border-color: #ADB41A;
}

.category-btn.active {
    background: #ADB41A;
    color: white;
    border-color: #ADB41A;
}

.install-dialog {
    padding: 32px;
    border: none;
    border-radius: 8px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    max-width: 500px;
    width: 90%;
    position: relative;
}

.install-dialog::backdrop {
    background: rgba(0, 0, 0, 0.5);
}

.install-dialog h3 {
    margin-top: 0;
    margin-bottom: 16px;
}

.install-command {
    background: var(--md-code-bg-color);
    border: 1px solid var(--md-default-fg-color--lightest);
    border-radius: 6px;
    padding: 16px;
    font-family: monospace;
    font-size: 0.9em;
    margin: 16px 0;
    position: relative;
}

.copy-button {
    position: absolute;
    right: 8px;
    top: 8px;
    background: #ADB41A;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 4px 8px;
    cursor: pointer;
    font-size: 0.8em;
}

.copy-button:hover {
    background: #9ca319;
}

.close-dialog {
    position: absolute;
    top: 12px;
    right: 12px;
    background: transparent;
    border: none;
    font-size: 24px;
    width: 32px;
    height: 32px;
    border-radius: 50%;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--md-default-fg-color--light);
    transition: all 0.2s;
}

.close-dialog:hover {
    background: var(--md-default-fg-color--lightest);
    color: var(--md-default-fg-color);
}
</style>

<div style="padding: 24px; background: var(--md-code-bg-color); border-radius: 8px; display: flex; align-items: center; gap: 24px;">
    <div style="flex: 1; text-wrap: balance;">
        <strong>Have you created a module for Maho?</strong> We'd love to feature it in our Marketplace!<br />
        Open source license (MIT, BSD3, OSL3, Apache), active maintenance, and good documentation required.
    </div>
    <a href="https://github.com/MahoCommerce/mahocommerce.com/issues/new?title=App%20Store%20Submission:%20[Module%20Name]&body=Module%20Name:%20%0ARepository%20URL:%20%0ACategory:%20%0ADescription:%20%0ALicense:%20" class="app-button app-button-primary" target="_blank" style="white-space: nowrap; flex-shrink: 0;">
        + Submit Module
    </a>
</div>

## Featured Modules

<div class="category-filter">
    <button class="category-btn active" data-filter="all" onclick="filterApps('all')">All Modules</button>
    <button class="category-btn" data-filter="b2b" onclick="filterApps('b2b')">B2B</button>
    <button class="category-btn" data-filter="developer-tools" onclick="filterApps('developer-tools')">Developer Tools</button>
    <button class="category-btn" data-filter="localization" onclick="filterApps('localization')">Localization</button>
    <button class="category-btn" data-filter="marketing" onclick="filterApps('marketing')">Marketing</button>
    <button class="category-btn" data-filter="payment" onclick="filterApps('payment')">Payment</button>
    <button class="category-btn" data-filter="performance" onclick="filterApps('performance')">Performance</button>
    <button class="category-btn" data-filter="seo" onclick="filterApps('seo')">SEO</button>
    <button class="category-btn" data-filter="security" onclick="filterApps('security')">Security</button>
</div>

<div class="app-grid">
    <!-- B2B Trade Registration -->
    <div class="app-card" data-category="b2b">
        <span class="app-category">B2B</span>
        <h3 class="app-title">B2B Trade Registration</h3>
        <p class="app-description">Trade account registration for Maho. Customers apply through a form, admins approve or decline from a queue, and approved applicants are moved into your wholesale customer group automatically, with notification emails at every step and form fields mapped onto the customer record.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mageaustralia/maho-module-b2b-registration')">
                    ↓ Install
                </button>
                <a href="https://github.com/mageaustralia/maho-module-b2b-registration" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Braintree Payment Gateway -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Braintree Payment Gateway</h3>
        <p class="app-description">Accept credit cards, PayPal, Apple Pay, and Google Pay with Braintree. Features 3D Secure support, vault storage, and comprehensive payment options.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mahocommerce/module-braintree')">
                    ↓ Install
                </button>
                <a href="https://github.com/MahoCommerce/module-braintree" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Brazilian Market -->
    <div class="app-card" data-category="localization">
        <span class="app-category">Localization</span>
        <h3 class="app-title">Brazilian Market</h3>
        <p class="app-description">Localize your Maho store for Brazil with address field customization, CPF/CNPJ validation with input masking, and automatic formatting for phone numbers and documents.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('ricardomartins/brazilian-market-maho')">
                    ↓ Install
                </button>
                <a href="https://github.com/r-martins/BrazilianMarket-Maho" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Cache Buster -->
    <div class="app-card" data-category="performance">
        <span class="app-category">Performance</span>
        <h3 class="app-title">Cache Buster</h3>
        <p class="app-description">Appends <code>?v=&lt;filemtime&gt;</code> to same-origin /skin/, /js/, /media/ asset URLs so browsers and CDNs refetch each file when it changes. No webserver rewrite rules required; works alongside built-in CSS/JS merging.</p>
        <div class="app-footer">
            <div class="app-actions">
                <a href="https://github.com/mageaustralia/maho-module-cachebuster" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Cloudflare Turnstile -->
    <div class="app-card" data-category="security">
        <span class="app-category">Security</span>
        <h3 class="app-title">Cloudflare Turnstile</h3>
        <p class="app-description">Replace Google reCAPTCHA with Cloudflare Turnstile for better privacy and user experience. Provides invisible CAPTCHA protection against bots and spam.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('fballiano/openmage-cloudflare-turnstile')">
                    ↓ Install
                </button>
                <a href="https://github.com/fballiano/openmage-cloudflare-turnstile" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- CSS/JS Versioning -->
    <div class="app-card" data-category="performance">
        <span class="app-category">Performance</span>
        <h3 class="app-title">CSS/JS Versioning</h3>
        <p class="app-description">Automatically version your CSS and JavaScript files to ensure browser cache busting when you deploy updates. Improves site performance and prevents stale cache issues.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('fballiano/openmage-cssjs-versioning')">
                    ↓ Install
                </button>
                <a href="https://github.com/fballiano/openmage-cssjs-versioning" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Custom Forms -->
    <div class="app-card" data-category="marketing">
        <span class="app-category">Marketing</span>
        <h3 class="app-title">Custom Forms</h3>
        <p class="app-description">Build any form in the admin - contact, lead capture, trade applications, surveys - and publish it storefront-side with spam protection, email notifications, and a submissions review grid.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mageaustralia/maho-module-custom-forms')">
                    ↓ Install
                </button>
                <a href="https://github.com/mageaustralia/maho-module-custom-forms" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- GNU Taler -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">GNU Taler</h3>
        <p class="app-description">Accept payments through GNU Taler, the free and open source, privacy-preserving payment system. Shoppers pay from a Taler wallet with a QR code or one click. Partial and full online refunds from the admin.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mahocommerce/module-taler')">
                    ↓ Install
                </button>
                <a href="https://github.com/MahoCommerce/module-taler" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- HiPay Fullservice -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">HiPay Fullservice</h3>
        <p class="app-description">Complete payment solution supporting 150+ payment methods worldwide. Includes fraud protection, one-click payments, and multi-currency support.</p>
        <div class="app-footer">
            <div class="app-actions">
                <a href="https://github.com/hipay/hipay-fullservice-sdk-magento1" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- HoneySpam -->
    <div class="app-card" data-category="security">
        <span class="app-category">Security</span>
        <h3 class="app-title">HoneySpam</h3>
        <p class="app-description">Protect your forms from spam using honeypot technique. Adds invisible fields to catch bots without affecting real users' experience.</p>
        <div class="app-footer">
            <div class="app-actions">
                <a href="https://github.com/magento-hackathon/HoneySpam" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Ignition -->
    <div class="app-card" data-category="developer-tools">
        <span class="app-category">Developer Tools</span>
        <h3 class="app-title">Ignition</h3>
        <p class="app-description">Beautiful error pages powered by Spatie Ignition, with detailed stack traces, request context, optional AI-generated solutions and Flare error reporting.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('empiricompany/maho-ignition')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/maho-ignition" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Image Cleaner -->
    <div class="app-card" data-category="developer-tools">
        <span class="app-category">Developer Tools</span>
        <h3 class="app-title">Image Cleaner</h3>
        <p class="app-description">Clean up unused product images from your media folder. Safely removes orphaned images to free up disk space and keep your media directory organized.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('fballiano/openmage-image-cleaner')">
                    ↓ Install
                </button>
                <a href="https://github.com/fballiano/openmage-image-cleaner" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Italian Fiscal Fields -->
    <div class="app-card" data-category="localization">
        <span class="app-category">Localization</span>
        <h3 class="app-title">Italian Fiscal Fields</h3>
        <p class="app-description">Add the fiscal data that Italian electronic invoicing requires: a private/company selector, Codice Fiscale, PEC email and Codice SdI, on the customer address book and the checkout billing form. Fields show only for the correct country and customer type, with format validation.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('empiricompany/maho-italian-fiscal-fields')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/maho-italian-fiscal-fields" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Maho DataSync -->
    <div class="app-card" data-category="developer-tools">
        <span class="app-category">Developer Tools</span>
        <h3 class="app-title">Maho DataSync</h3>
        <p class="app-description">Synchronize data between Maho/OpenMage instances with full entity support. Easily transfer products, customers, and other data across environments.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mageaustralia/maho-datasync')">
                    ↓ Install
                </button>
                <a href="https://github.com/mageaustralia/maho-datasync" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Mollie Payments -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Mollie Payments</h3>
        <p class="app-description">Mollie payment gateway with 28 methods including iDEAL, Bancontact, credit cards (inline via Mollie Components), PayPal, Apple Pay, Google Pay, SEPA and EU-local options. Online refunds and webhook reconciliation included.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mahocommerce/module-mollie')">
                    ↓ Install
                </button>
                <a href="https://github.com/MahoCommerce/module-mollie" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Nexi XPay Build -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Nexi XPay Build</h3>
        <p class="app-description">Accept credit cards through Nexi's XPay Build gateway with an embedded checkout form, no redirect. Card data is entered in SDK-managed iframes so it never touches your server, with one-click saved cards, immediate or deferred capture, and online refunds from the admin.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('empiricompany/maho-nexi-xpaybuild')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/maho_nexi_xpaybuild" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- No Cache Header -->
    <div class="app-card" data-category="performance">
        <span class="app-category">Performance</span>
        <h3 class="app-title">No Cache Header</h3>
        <p class="app-description">Disables browser caching on all frontend pages by sending <code>Cache-Control: no-store, no-cache, must-revalidate</code> and <code>Pragma: no-cache</code> headers.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('empiricompany/maho-nocacheheader')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/maho_nocacheheader" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Orphaned Config Cleaner -->
    <div class="app-card" data-category="developer-tools">
        <span class="app-category">Developer Tools</span>
        <h3 class="app-title">Orphaned Config Cleaner</h3>
        <p class="app-description">Clean up orphaned configuration entries from your database. Helps maintain a clean system by removing obsolete configuration values.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('hirale/openmage-orphaned-config')">
                    ↓ Install
                </button>
                <a href="https://github.com/hirale/openmage-orphaned-config" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- PagBank Connect -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">PagBank Connect</h3>
        <p class="app-description">Brazilian stores can now accept local payments like PIX, Boleto and Credit Card (with 3D Secure, installments, etc) via PagBank UOL.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('ricardomartins/pagbank-magento1')">
                    ↓ Install
                </button>
                <a href="https://github.com/r-martins/PagBank-Magento1" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Przelewy24 -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Przelewy24</h3>
        <p class="app-description">Accept payments through Przelewy24, one of Poland's most popular payment processors. Features gateway redirect flow, webhook support with SHA384 verification, automatic polling safety net, and sandbox mode for testing.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mahocommerce/module-przelewy24')">
                    ↓ Install
                </button>
                <a href="https://github.com/MahoCommerce/module-przelewy24" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Product Badges -->
    <div class="app-card" data-category="marketing">
        <span class="app-category">Marketing</span>
        <h3 class="app-title">Product Badges</h3>
        <p class="app-description">Add customizable badges to your products like "New", "Sale", "Best Seller" and more. Highly configurable with support for custom conditions and styling.</p>
        <div class="app-footer">
            <div class="app-actions">
                <a href="https://github.com/customgento/CustomGento_ProductBadges" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Product Labels -->
    <div class="app-card" data-category="marketing">
        <span class="app-category">Marketing</span>
        <h3 class="app-title">Product Labels</h3>
        <p class="app-description">Rule-driven product labels for category listings, product pages, widgets and carousels, built on the native catalog price rule conditions. Text and images per store view with dynamic placeholders like <code>{discount_percent}</code>, a live preview in the rule, and one query per page on the storefront.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('empiricompany/maho-product-labels')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/maho-product-labels" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Razorpay -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Razorpay</h3>
        <p class="app-description">Accept payments through Razorpay, India's leading payment gateway, with Razorpay Checkout. Creates a Razorpay order for each Maho order, verifies payment signatures server-side, and supports the payment.captured webhook as a backup.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('kalp707/maho-razorpay')">
                    ↓ Install
                </button>
                <a href="https://github.com/kalp707/maho-razorpay" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Revolut -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Revolut</h3>
        <p class="app-description">Accept payments via Revolut Pay with a hosted redirect checkout. Includes automatic webhook registration, signing secret management, and support for Authorize Only or Authorize and Capture flows.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mahocommerce/module-revolut')">
                    ↓ Install
                </button>
                <a href="https://github.com/MahoCommerce/module-revolut" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- reCAPTCHA -->
    <div class="app-card" data-category="security">
        <span class="app-category">Security</span>
        <h3 class="app-title">reCAPTCHA</h3>
        <p class="app-description">Add Google reCAPTCHA v2 or v3 to protect your store forms from spam and automated attacks. Supports contact, registration, and review forms.</p>
        <div class="app-footer">
            <div class="app-actions">
                <a href="https://github.com/empiricompany/reCaptcha" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- URL Manager -->
    <div class="app-card" data-category="seo">
        <span class="app-category">SEO</span>
        <h3 class="app-title">404 URL Manager</h3>
        <p class="app-description">Advanced 404 URL manager for tracking, redirecting, and managing 404 errors with smart suggestions and email notifications.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('mageaus/urlmanager')">
                    ↓ Install
                </button>
                <a href="https://github.com/mageaustralia/mageaus-urlmanager" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- TikTok Tracking -->
    <div class="app-card" data-category="marketing">
        <span class="app-category">Marketing</span>
        <h3 class="app-title">TikTok Tracking</h3>
        <p class="app-description">TikTok Pixel integration with automatic e-commerce event tracking. Track page views, product views, add to cart, and purchase events for TikTok advertising campaigns.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('empiricompany/openmage-tiktok-tracking')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/openmage-tiktok-tracking" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Size Chart -->
    <div class="app-card" data-category="marketing">
        <span class="app-category">Marketing</span>
        <h3 class="app-title">Size Chart</h3>
        <p class="app-description">Create reusable size guides in the admin with the WYSIWYG editor, assign them to products, and show a "Size Guide" link that opens the chart in a modal on the product page.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('kalp707/maho-sizechart')">
                    ↓ Install
                </button>
                <a href="https://github.com/kalp707/maho-sizechart" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Stripe Payments -->
    <div class="app-card" data-category="payment">
        <span class="app-category">Payment</span>
        <h3 class="app-title">Stripe Payments</h3>
        <p class="app-description">Accept payments with Stripe's modern payment infrastructure. Supports cards, wallets, and local payment methods with built-in fraud protection.</p>
        <div class="app-footer">
            <div class="app-actions">
                <a href="https://github.com/mageaustralia/maho-module-stripe" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>

    <!-- Theme Kit -->
    <div class="app-card" data-category="developer-tools">
        <span class="app-category">Developer Tools</span>
        <h3 class="app-title">Theme Kit</h3>
        <p class="app-description">Developer-only toolkit for Maho storefront themes. Adds a /theme-kit-dev preview page, limited to the developer IP allowlist, where the active theme renders its base UI elements, from buttons and forms to product cards and carousels. Also adds a --pack option to the theme build command. Install it in require-dev, so it stays out of production.</p>
        <div class="app-footer">
            <div class="app-actions">
                <button class="app-button app-button-primary" onclick="showInstallModal('--dev empiricompany/maho-theme-kit')">
                    ↓ Install
                </button>
                <a href="https://github.com/empiricompany/maho-theme-kit" class="app-button app-button-primary" target="_blank">
                    View Details →
                </a>
            </div>
        </div>
    </div>
</div>

<!-- Install Dialog -->
<dialog class="install-dialog" id="installDialog">
    <button class="close-dialog" onclick="closeInstallModal()" aria-label="Close dialog">×</button>
    <h3>Install Module</h3>
    <p>Run this command in your Maho project root:</p>
    <div class="install-command">
        <code id="installCommand">composer require package-name</code>
        <button class="copy-button" onclick="copyInstallCommand()">Copy</button>
    </div>
</dialog>

<script>
function filterApps(category) {
    const cards = document.querySelectorAll('.app-card');
    const buttons = document.querySelectorAll('.category-btn');
    
    // Update active button
    buttons.forEach(btn => {
        btn.classList.toggle('active', btn.dataset.filter === category);
    });
    
    // Filter cards
    cards.forEach(card => {
        if (category === 'all' || card.dataset.category === category) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

function showInstallModal(packageName) {
    const dialog = document.getElementById('installDialog');
    const command = document.getElementById('installCommand');
    command.textContent = `composer require ${packageName}`;
    dialog.showModal();
}

function closeInstallModal() {
    document.getElementById('installDialog').close();
}

// Close dialog when clicking outside
document.getElementById('installDialog').addEventListener('click', function(event) {
    const rect = this.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right ||
        event.clientY < rect.top || event.clientY > rect.bottom) {
        this.close();
    }
});

function copyInstallCommand() {
    const command = document.getElementById('installCommand');
    navigator.clipboard.writeText(command.textContent).then(() => {
        const button = event.target;
        const originalText = button.textContent;
        button.textContent = 'Copied!';
        setTimeout(() => {
            button.textContent = originalText;
        }, 2000);
    });
}
</script>