<?php
/**
 * Plugin Name: Visaku Rank Engine
 * Description: Lapisan SEO teknis otomatis untuk situs WordPress Visaku (id, co.id, co, org, sbs). Tanpa ubah DNS. Aman bersama AIOSEO / Yoast / RankMath.
 * Version: 1.3.2
 * Author: Visaku
 *
 * PASANG: Plugins > Add New > Upload (satu plugin saja), lalu Activate. Nama fungsi unik (vrx_) sehingga tidak bentrok dengan versi lama.
 */

if (!defined('ABSPATH')) {
    exit;
}
if (!defined('VRX_LOADED') && !function_exists('vrx_sites')) {
define('VRX_LOADED', '1.3.2');

/* ==========================================================================
 * 1. KONFIGURASI  (ubah di sini; kunci = domain tanpa www)
 * ========================================================================== */
function vrx_sites()
{
    return array(
        'visaku.id' => array(
            'indexnow'   => false,
            'verify'     => array('google' => 'TqAv6EIWh-qe3ZMqkxWIwrmJn3kc_1yHrtdlxAjSXLA'),
            'lang'       => 'id',
            'home_title' => 'Jasa KITAS, Visa & RPTKA Indonesia | Visaku sejak 2009',
            'home_desc'  => 'Jasa pengurusan KITAS, KITAP, visa kerja, RPTKA, MERP, dan legalitas usaha untuk WNA di Indonesia. Proses resmi, biaya transparan, konsultasi gratis via WhatsApp.',
            'service_type' => 'Jasa KITAS, Visa, RPTKA dan Legalitas Usaha untuk WNA',
            'news_lang'  => 'id',
            'noindex_slugs' => array(
                'team-members-v2', 'team-single', 'case-studies-*', 'home-version-*', 'onepage-*', 'cyber-security',
                'cloud-computing', 'strategies', 'analytic-solutions', 'solution', 'analysis-of-security',
                'social-media-app', 'artificial', 'shop', 'shop-2', 'cart', 'cart-2', 'checkout', 'checkout-2',
                'my-account', 'my-account-2', 'blog-grid', 'blog-grid-2',
            ),
            'auto_links' => array(
                'RPTKA'               => '/izin-tenaga-kerja-asing/',
                'Exit Permit Only'    => '/exit-permit-only-epo/',
                'Multiple Exit Re-Entry Permit' => '/multiple-exit-re-permit-merp/',
                'MERP'                => '/multiple-exit-re-permit-merp/',
                'SKTT'                => '/sktt-surat-keterangan-tempat-tinggal/',
                'Laporan Keberadaan'  => '/laporan-keberadaan-lakeb/',
                'naturalisasi'        => '/naturalisasi-dan-kawin-campur/',
                'visa lansia'         => '/visa-lansia-retired/',
                'PT PMA'              => '/jasa-pendirian-pt-pma-penanaman-modal-asing/',
            ),
        ),
        'visaku.co.id' => array(
            'verify'     => array('google' => '8x2Ftby0G14X84X7pomRcOJTdTyMAa_XQ-qMhm46Guk'),
            'lang'       => 'id',
            'home_title' => 'Visaku Indonesia | Konsultan Legalitas Visa, KITAS & PT PMA',
            'home_desc'  => 'Konsultan legalitas untuk ekspatriat dan investor: visa kerja, KITAS, KITAP, RPTKA, pendirian PT PMA, dan perizinan usaha di seluruh Indonesia.',
            'service_type' => 'Konsultan Visa, KITAS dan Legalitas Usaha',
            'news_lang'  => 'id',
            'auto_links' => array(),
        ),
        'visaku.org' => array(
            'verify'     => array('google' => 'GadvIVxw1WpoPT3NPU8IBBjYnejnBxYcA_DreppFol4'),
            'lang'       => 'id',
            'home_title' => 'Visaku.org | Kabar & Panduan KITAS, Visa Indonesia Terbaru',
            'home_desc'  => 'Berita, panduan, dan analisis terbaru seputar KITAS, KITAP, visa, dan kebijakan imigrasi Indonesia untuk WNA dan HRD perusahaan.',
            'service_type' => 'Informasi KITAS dan Visa Indonesia',
            'news_lang'  => 'id',
            'auto_links' => array(),
            'offtopic_noindex' => true,   // artikel di luar topik imigrasi/visa otomatis noindex
        ),
        'visaku.co' => array(
            'verify'     => array('google' => '_K68jdVpY1fH0c9y2PCU41YP0OBhSAi9VpMmrujirvY'),
            'lang'       => 'en',
            'home_title' => 'Indonesia Visa & KITAS Services | e-Visa, Digital Nomad, KITAP | Visaku',
            'home_desc'  => 'Apply for your Indonesia e-Visa, KITAS or KITAP online. Single and multiple entry visas, digital nomad visa, PMA company setup. Fast, official and transparent.',
            'service_type' => 'Indonesia Visa and KITAS Services',
            'news_lang'  => 'en',
            'auto_links' => array(),
        ),
        'visaku.sbs' => array(
            'lang'       => 'en',
            'home_title' => 'Indonesia Immigration Services for Expats | Visas, KITAS & Work Permits | Visaku',
            'home_desc'  => 'Immigration support in Indonesia for individuals and businesses: visa applications, stay permits, work permits (RPTKA) and expatriate formalities.',
            'service_type' => 'Indonesia Immigration Services',
            'news_lang'  => 'en',
            'auto_links' => array(),
        ),
    );
}

function vrx_common()
{
    return array(
        'brand'    => 'Visaku',
        'phone'    => '+6287811021198',
        'email'    => 'cs@visaku.id',
        'founded'  => '2009',
        'same_as'  => array(
            'https://visaku.id/',
            'https://visaku.co.id/',
            'https://visaku.co/',
            'https://visaku.net/',
            'https://visaku.org/',
            'https://visaku.sbs/',
            'https://www.facebook.com/visaku.id/',
            'https://www.instagram.com/myvisaku.id',
            'https://twitter.com/visakuindonesia',
        ),
        'news_feed' => 'https://visaku.net/news-feed.json',
        'ai_bots'   => array('GPTBot', 'ClaudeBot', 'PerplexityBot', 'Google-Extended', 'CCBot', 'anthropic-ai', 'OAI-SearchBot'),
        'noindex_archives' => true,   // tag, tanggal, penulis, lampiran, pencarian
        'strip_meta_keywords' => true,
        'perf_cleanup' => true,
        'security_headers' => true,
        'host_redirect' => true,      // www <-> non-www sesuai Settings > General (aman, anti-loop)
    );
}

function vrx_host()
{
    $h = parse_url(home_url('/'), PHP_URL_HOST);
    $h = strtolower((string) $h);
    return preg_replace('/^www\./', '', $h);
}

function vrx_site()
{
    $sites = vrx_sites();
    $h = vrx_host();
    $def = array(
        'lang' => 'id', 'home_title' => '', 'home_desc' => '', 'service_type' => 'Visa and KITAS Services',
        'news_lang' => 'id', 'auto_links' => array(), 'verify' => array(), 'offtopic_noindex' => false, 'noindex_slugs' => array(),
        'indexnow' => true,    // false = serahkan IndexNow ke AIOSEO / plugin lain
        'autolinks' => true,   // tautan internal otomatis
        'auto_news' => true,   // sisipkan kabar KITAS/visa otomatis di akhir beranda

    );
    if (isset($sites[$h]) && is_array($sites[$h])) {
        return array_merge($def, $sites[$h]);
    }
    return $def;
}

/* Meta verifikasi Google/Bing (isi 'verify' => array('google' => 'TOKEN', 'bing' => 'TOKEN') pada domain terkait) */
add_action('wp_head', 'vrx_verify_meta', 1);
function vrx_verify_meta()
{
    $s = vrx_site();
    if (empty($s['verify']) || !is_array($s['verify'])) {
        return;
    }
    if (!empty($s['verify']['google'])) {
        echo '<meta name="google-site-verification" content="' . esc_attr($s['verify']['google']) . '">' . "
";
    }
    if (!empty($s['verify']['bing'])) {
        echo '<meta name="msvalidate.01" content="' . esc_attr($s['verify']['bing']) . '">' . "
";
    }
}

/* Halaman sampah/demo (slug cocok daftar situs + bawaan WordPress) */
function vrx_is_junk($post)
{
    if (!is_object($post) || empty($post->post_name)) {
        return false;
    }
    $s   = vrx_site();
    $pat = array_merge(array('sample-page', 'hello-world'), is_array($s['noindex_slugs']) ? $s['noindex_slugs'] : array());
    foreach ($pat as $p) {
        if ($post->post_name === $p) {
            return true;
        }
        if (strpos($p, '*') !== false && function_exists('fnmatch') && fnmatch($p, $post->post_name)) {
            return true;
        }
    }
    return false;
}

/* Apakah sebuah artikel relevan dengan topik imigrasi/visa/izin tinggal? */
function vrx_on_topic($post)
{
    if (!is_object($post)) {
        return true;
    }
    $re = '/\b(kitas|kitap|itas|itap|visa|imigrasi|keimigrasian|izin tinggal|rptka|tka|wna|orang asing|paspor|passport|immigration|expat|residence permit|work permit|overstay|merp|deportasi|pt pma)\b/iu';
    if (preg_match($re, $post->post_title)) {
        return true;
    }
    $text = wp_strip_all_tags($post->post_content);
    $n = preg_match_all($re, $text, $m);
    return ($n !== false && $n >= 4);
}

/* Hentikan semua fungsi ini bila terjadi galat: situs tidak boleh pernah error karena SEO. */
function vrx_safe($fn)
{
    return function () use ($fn) {
        try {
            return call_user_func_array($fn, func_get_args());
        } catch (\Exception $e) {
            return func_num_args() ? func_get_arg(0) : null;
        } catch (\Throwable $e) {
            return func_num_args() ? func_get_arg(0) : null;
        }
    };
}

/* ==========================================================================
 * 2. REDIRECT HOST (www <-> non-www) & HTTPS  — tanpa menyentuh DNS
 * ========================================================================== */
add_action('init', 'vrx_host_redirect', 1);
function vrx_host_redirect()
{
    $c = vrx_common();
    if (empty($c['host_redirect'])) {
        return;
    }
    if (is_admin() || (defined('WP_CLI') && WP_CLI) || (defined('DOING_CRON') && DOING_CRON)) {
        return;
    }
    if (!isset($_SERVER['REQUEST_METHOD']) || $_SERVER['REQUEST_METHOD'] !== 'GET') {
        return;
    }
    $target = parse_url(home_url('/'), PHP_URL_HOST);
    $scheme = parse_url(home_url('/'), PHP_URL_SCHEME);
    if (!$target || !isset($_SERVER['HTTP_HOST'])) {
        return;
    }
    $req_host = strtolower(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST']));
    $target   = strtolower($target);
    // hanya padanan www <-> non-www dari host WordPress yang sama (anti-loop)
    if ($req_host !== $target && ($req_host === 'www.' . $target || 'www.' . $req_host === $target)) {
        $uri = isset($_SERVER['REQUEST_URI']) ? $_SERVER['REQUEST_URI'] : '/';
        wp_redirect($scheme . '://' . $target . $uri, 301);
        exit;
    }
}

/* ==========================================================================
 * 3. PEMBERSIH & PENYEMPURNA HTML (output buffer, hanya halaman publik)
 * ========================================================================== */
add_action('template_redirect', 'vrx_start_buffer', 0);
function vrx_start_buffer()
{
    if (is_admin() || is_feed() || is_robots() || is_trackback() || (defined('REST_REQUEST') && REST_REQUEST) || (function_exists('wp_doing_ajax') && wp_doing_ajax())) {
        return;
    }
    if (isset($_SERVER['REQUEST_METHOD']) && $_SERVER['REQUEST_METHOD'] !== 'GET') {
        return;
    }
    ob_start('vrx_filter_html');
}

function vrx_filter_html($html)
{
    try {
        if (!is_string($html) || stripos($html, '</head>') === false) {
            return $html;
        }
        $c    = vrx_common();
        $site = vrx_site();
        $is_front = (function_exists('is_front_page') && is_front_page());

        // 3a. Hapus <meta name="keywords"> (diabaikan Google, hanya memberatkan HTML)
        if (!empty($c['strip_meta_keywords'])) {
            $html = preg_replace('/<meta\s+name=["\']keywords["\'][^>]*>\s*/i', '', $html);
        }

        // 3b. Beranda: judul & deskripsi bersih, unik per domain
        if ($is_front && $site['home_title'] !== '') {
            $t = esc_html($site['home_title']);
            $d = esc_attr($site['home_desc']);
            $ta = esc_attr($site['home_title']);
            $html = preg_replace('/<title[^>]*>.*?<\/title>/is', '<title>' . $t . '</title>', $html, 1);
            if (preg_match('/<meta\s+name=["\']description["\']/i', $html)) {
                $html = preg_replace('/(<meta\s+name=["\']description["\']\s+content=)(["\']).*?\2/is', '$1"' . $d . '"', $html, 1);
            } else {
                $html = str_ireplace('</title>', '</title>' . "\n" . '<meta name="description" content="' . $d . '">', $html);
            }
            $html = preg_replace('/(<meta\s+property=["\']og:title["\']\s+content=)(["\']).*?\2/is', '$1"' . $ta . '"', $html);
            $html = preg_replace('/(<meta\s+property=["\']og:description["\']\s+content=)(["\']).*?\2/is', '$1"' . $d . '"', $html);
            $html = preg_replace('/(<meta\s+name=["\']twitter:title["\']\s+content=)(["\']).*?\2/is', '$1"' . $ta . '"', $html);
            $html = preg_replace('/(<meta\s+name=["\']twitter:description["\']\s+content=)(["\']).*?\2/is', '$1"' . $d . '"', $html);
        }

        // 3c. Bahasa dokumen & og:locale yang benar
        $locale = ($site['lang'] === 'en') ? 'en_US' : 'id_ID';
        $html = preg_replace('/(<meta\s+property=["\']og:locale["\']\s+content=)(["\']).*?\2/i', '$1"' . $locale . '"', $html);
        $html = preg_replace('/(<meta\s+name=["\']language["\']\s+content=)(["\']).*?\2/i', '$1"' . $site['lang'] . '"', $html);

        // 3d. Data terstruktur tambahan (tanpa menggandakan milik plugin SEO)
        $extra = vrx_jsonld($c, $site, $is_front, $html);
        if ($extra !== '') {
            $html = preg_replace('/<\/head>/i', $extra . "\n</head>", $html, 1);
        }
        return $html;
    } catch (\Exception $e) {
        return $html;
    } catch (\Throwable $e) {
        return $html;
    }
}

function vrx_jsonld($c, $site, $is_front, $html)
{
    $graph = array();
    $home  = home_url('/');
    $name  = get_bloginfo('name');

    if ($is_front && stripos($html, '"ProfessionalService"') === false) {
        $graph[] = array(
            '@type'        => 'ProfessionalService',
            '@id'          => $home . '#vsk-service',
            'name'         => $c['brand'],
            'alternateName' => $name,
            'url'          => $home,
            'description'  => $site['home_desc'],
            'telephone'    => $c['phone'],
            'email'        => $c['email'],
            'foundingDate' => $c['founded'],
            'areaServed'   => array('@type' => 'Country', 'name' => 'Indonesia'),
            'serviceType'  => $site['service_type'],
            'inLanguage'   => $site['lang'],
            'sameAs'       => $c['same_as'],
            'contactPoint' => array(
                '@type'             => 'ContactPoint',
                'telephone'         => $c['phone'],
                'contactType'       => 'customer service',
                'availableLanguage' => array('Indonesian', 'English'),
                'hoursAvailable'    => array(
                    '@type'     => 'OpeningHoursSpecification',
                    'dayOfWeek' => array('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'),
                    'opens'     => '08:00',
                    'closes'    => '19:45',
                ),
            ),
        );
    }

    // Breadcrumb untuk halaman tunggal bila belum ada
    if (!$is_front && is_singular() && stripos($html, '"BreadcrumbList"') === false) {
        $items = array(array('@type' => 'ListItem', 'position' => 1, 'name' => $name, 'item' => $home));
        $pos = 2;
        if (is_singular('post')) {
            $cats = get_the_category();
            if (!empty($cats)) {
                $items[] = array('@type' => 'ListItem', 'position' => $pos++, 'name' => $cats[0]->name, 'item' => get_category_link($cats[0]->term_id));
            }
        }
        $items[] = array('@type' => 'ListItem', 'position' => $pos, 'name' => wp_strip_all_tags(get_the_title()), 'item' => get_permalink());
        $graph[] = array('@type' => 'BreadcrumbList', '@id' => get_permalink() . '#vsk-breadcrumb', 'itemListElement' => $items);
    }

    // Artikel untuk post bila belum ada
    if (!$is_front && is_singular('post') && stripos($html, '"Article"') === false && stripos($html, '"BlogPosting"') === false && stripos($html, '"NewsArticle"') === false) {
        $img = get_the_post_thumbnail_url(null, 'full');
        $art = array(
            '@type'            => 'Article',
            '@id'              => get_permalink() . '#vsk-article',
            'headline'         => wp_strip_all_tags(get_the_title()),
            'mainEntityOfPage' => get_permalink(),
            'datePublished'    => get_the_date('c'),
            'dateModified'     => get_the_modified_date('c'),
            'inLanguage'       => $site['lang'],
            'author'           => array('@type' => 'Organization', 'name' => $c['brand'], 'url' => $home),
            'publisher'        => array('@type' => 'Organization', 'name' => $c['brand'], 'url' => $home),
        );
        if ($img) {
            $art['image'] = $img;
        }
        $graph[] = $art;
    }

    if (empty($graph)) {
        return '';
    }
    $json = wp_json_encode(array('@context' => 'https://schema.org', '@graph' => $graph), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    return '<script type="application/ld+json" id="vsk-seo-jsonld">' . $json . '</script>';
}

/* ==========================================================================
 * 4. ROBOTS: noindex untuk halaman tipis, bot AI diizinkan, sitemap terdaftar
 * ========================================================================== */
add_filter('wp_robots', 'vrx_wp_robots', 99);
function vrx_wp_robots($robots)
{
    try {
        $c = vrx_common();
        $robots['max-image-preview'] = 'large';
        $robots['max-snippet']       = '-1';
        $robots['max-video-preview'] = '-1';
        $site = vrx_site();
        if (is_singular() && vrx_is_junk(get_post())) {
            unset($robots['index']);
            $robots['noindex'] = true;
            $robots['follow']  = true;
        }
        if (!empty($site['offtopic_noindex']) && is_singular('post') && !vrx_on_topic(get_post())) {
            unset($robots['index']);
            $robots['noindex'] = true;
            $robots['follow']  = true;
        }
        if (!empty($c['noindex_archives'])) {
            $thin = is_search() || is_404() || is_attachment() || is_tag() || is_date() || is_author() || (is_paged() && !is_singular());
            if ($thin) {
                unset($robots['index']);
                $robots['noindex'] = true;
                $robots['follow']  = true;
            }
        }
    } catch (\Throwable $e) {
        return $robots;
    }
    return $robots;
}

add_filter('robots_txt', 'vrx_robots_txt', 99, 2);
function vrx_robots_txt($output, $public)
{
    if (!$public) {
        return $output;
    }
    $c = vrx_common();
    $add = "\n# Visaku SEO Engine\n";
    foreach ($c['ai_bots'] as $bot) {
        $add .= "User-agent: " . $bot . "\nAllow: /\n";
    }
    $add .= "\nUser-agent: *\nDisallow: /?s=\nDisallow: /search/\nDisallow: /*?replytocom=\n";
    if (stripos($output, 'sitemap:') === false) {
        $add .= "\nSitemap: " . home_url('/wp-sitemap.xml') . "\n";
    }
    return $output . $add;
}

/* ==========================================================================
 * 5. INDEXNOW (Bing, Yandex, DuckDuckGo via indeks Bing) — otomatis saat publish
 * ========================================================================== */
function vrx_indexnow_key()
{
    return md5('visaku-indexnow|' . vrx_host());
}

add_action('template_redirect', 'vrx_virtual_files', 1);
function vrx_virtual_files()
{
    $path = isset($_SERVER['REQUEST_URI']) ? parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH) : '';
    $path = rtrim((string) $path, '/');
    if ($path === '/' . vrx_indexnow_key() . '.txt') {
        status_header(200);
        header('Content-Type: text/plain; charset=utf-8');
        echo vrx_indexnow_key();
        exit;
    }
    if ($path === '/llms.txt') {
        status_header(200);
        header('Content-Type: text/plain; charset=utf-8');
        echo vrx_llms_txt();
        exit;
    }
}

function vrx_indexnow($urls)
{
    try {
        $site = vrx_site();
        if (empty($site['indexnow'])) {
            return;
        }
        $urls = array_values(array_unique(array_filter($urls)));
        if (empty($urls)) {
            return;
        }
        $body = wp_json_encode(array(
            'host'        => parse_url(home_url('/'), PHP_URL_HOST),
            'key'         => vrx_indexnow_key(),
            'keyLocation' => home_url('/' . vrx_indexnow_key() . '.txt'),
            'urlList'     => array_slice($urls, 0, 100),
        ));
        wp_remote_post('https://api.indexnow.org/IndexNow', array(
            'timeout'  => 5,
            'blocking' => false,
            'headers'  => array('Content-Type' => 'application/json; charset=utf-8'),
            'body'     => $body,
        ));
    } catch (\Throwable $e) {
        return;
    }
}

add_action('transition_post_status', 'vrx_on_publish', 10, 3);
function vrx_on_publish($new, $old, $post)
{
    if ($new !== 'publish' || !is_object($post)) {
        return;
    }
    $pt = get_post_type_object($post->post_type);
    if (!$pt || empty($pt->public)) {
        return;
    }
    vrx_indexnow(array(get_permalink($post), home_url('/')));
}

add_action('init', 'vrx_schedule');
function vrx_schedule()
{
    if (!wp_next_scheduled('vrx_daily')) {
        wp_schedule_event(time() + 600, 'daily', 'vrx_daily');
    }
}
add_action('vrx_daily', 'vrx_daily_run');
function vrx_daily_run()
{
    $q = new WP_Query(array(
        'post_type' => array('post', 'page'), 'post_status' => 'publish', 'posts_per_page' => 30,
        'orderby' => 'modified', 'order' => 'DESC', 'no_found_rows' => true, 'fields' => 'ids',
        'date_query' => array(array('column' => 'post_modified_gmt', 'after' => '3 days ago')),
    ));
    $urls = array(home_url('/'));
    foreach ($q->posts as $id) {
        $urls[] = get_permalink($id);
    }
    vrx_indexnow($urls);
}

/* ==========================================================================
 * 6. llms.txt (untuk mesin pencari AI / GEO)
 * ========================================================================== */
function vrx_llms_txt()
{
    $cached = get_transient('vrx_llms_v11');
    if ($cached) {
        return $cached;
    }
    $c = vrx_common();
    $s = vrx_site();
    $out  = '# ' . get_bloginfo('name') . "\n\n";
    $out .= '> ' . ($s['home_desc'] !== '' ? $s['home_desc'] : get_bloginfo('description')) . "\n\n";
    $out .= 'Kontak / Contact: WhatsApp ' . $c['phone'] . ' · ' . $c['email'] . "\n";
    $out .= 'Situs resmi Visaku / Official Visaku sites: ' . implode(', ', array_slice($c['same_as'], 0, 6)) . "\n\n";
    $out .= "## Halaman penting / Key pages\n";
    $pages = get_posts(array('post_type' => 'page', 'post_status' => 'publish', 'numberposts' => 40, 'orderby' => 'menu_order modified', 'order' => 'ASC'));
    foreach ($pages as $p) {
        if (vrx_is_junk($p) || preg_match('#/(cart|checkout|my-account|shop|sample-page)/?$#i', get_permalink($p))) {
            continue;
        }
        $out .= '- [' . wp_strip_all_tags($p->post_title) . '](' . get_permalink($p) . ")\n";
    }
    $out .= "\n## Artikel terbaru / Latest articles\n";
    $posts = get_posts(array('post_type' => 'post', 'post_status' => 'publish', 'numberposts' => 30));
    foreach ($posts as $p) {
        if (vrx_is_junk($p) || (!empty($s['offtopic_noindex']) && !vrx_on_topic($p))) {
            continue;
        }
        $out .= '- [' . wp_strip_all_tags($p->post_title) . '](' . get_permalink($p) . ")\n";
    }
    $out .= "\nCatatan: informasi bersifat umum dan dapat berubah; verifikasi ke Ditjen Imigrasi.\n";
    set_transient('vrx_llms_v11', $out, 12 * HOUR_IN_SECONDS);
    return $out;
}

/* ==========================================================================
 * 7. PERFORMA (Core Web Vitals) & KEBERSIHAN
 * ========================================================================== */
add_action('init', 'vrx_cleanup');
function vrx_cleanup()
{
    $c = vrx_common();
    if (empty($c['perf_cleanup'])) {
        return;
    }
    remove_action('wp_head', 'print_emoji_detection_script', 7);
    remove_action('wp_print_styles', 'print_emoji_styles');
    remove_action('wp_head', 'wp_generator');
    remove_action('wp_head', 'wlwmanifest_link');
    remove_action('wp_head', 'rsd_link');
    remove_action('wp_head', 'wp_shortlink_wp_head', 10);
    remove_action('wp_head', 'wp_oembed_add_discovery_links');
    add_filter('the_generator', '__return_empty_string');
}

add_action('wp_enqueue_scripts', 'vrx_dequeue', 100);
function vrx_dequeue()
{
    $c = vrx_common();
    if (!empty($c['perf_cleanup'])) {
        wp_dequeue_script('wp-embed');
    }
}

add_filter('wp_get_attachment_image_attributes', 'vrx_img_attrs', 20, 2);
function vrx_img_attrs($attr, $attachment)
{
    try {
        if (empty($attr['alt']) && is_object($attachment)) {
            $t = trim(wp_strip_all_tags($attachment->post_title));
            $t = trim(preg_replace('/[-_]+/', ' ', $t));
            if ($t !== '') {
                $attr['alt'] = $t;
            }
        }
        if (empty($attr['decoding'])) {
            $attr['decoding'] = 'async';
        }
    } catch (\Throwable $e) {
        return $attr;
    }
    return $attr;
}

add_filter('language_attributes', 'vrx_lang_attr', 20);
function vrx_lang_attr($out)
{
    $s = vrx_site();
    $code = ($s['lang'] === 'en') ? 'en-US' : 'id-ID';
    if (stripos($out, 'lang=') !== false) {
        return preg_replace('/lang=["\'][^"\']*["\']/i', 'lang="' . $code . '"', $out);
    }
    return $out . ' lang="' . $code . '"';
}

add_action('send_headers', 'vrx_headers');
function vrx_headers()
{
    $c = vrx_common();
    if (empty($c['security_headers']) || headers_sent()) {
        return;
    }
    header('X-Content-Type-Options: nosniff');
    header('Referrer-Policy: strict-origin-when-cross-origin');
    if (is_ssl()) {
        header('Strict-Transport-Security: max-age=15552000');
    }
}

/* ==========================================================================
 * 8. TAUTAN INTERNAL OTOMATIS (hanya situs sendiri, maks. 3 per halaman)
 * ========================================================================== */
add_filter('the_content', 'vrx_auto_links', 30);
function vrx_auto_links($content)
{
    try {
        if (!is_singular() || !in_the_loop() || !is_main_query()) {
            return $content;
        }
        $s = vrx_site();
        $map = $s['auto_links'];
        if (empty($s['autolinks']) || empty($map) || !is_array($map)) {
            return $content;
        }
        $self = untrailingslashit(get_permalink());
        $done = 0;
        $max  = 3;
        $parts = preg_split('/(<[^>]+>)/', $content, -1, PREG_SPLIT_DELIM_CAPTURE);
        $skip  = 0; // kedalaman tag yang tidak boleh disentuh
        $used  = array();
        for ($i = 0; $i < count($parts); $i++) {
            $p = $parts[$i];
            if ($p === '') {
                continue;
            }
            if ($p[0] === '<') {
                if (preg_match('/^<(a|h[1-6]|script|style|button|code|pre|textarea)\b/i', $p)) {
                    $skip++;
                } elseif (preg_match('/^<\/(a|h[1-6]|script|style|button|code|pre|textarea)\b/i', $p)) {
                    $skip = max(0, $skip - 1);
                }
                continue;
            }
            if ($skip > 0 || $done >= $max) {
                continue;
            }
            foreach ($map as $kw => $url) {
                if ($done >= $max) {
                    break;
                }
                if (isset($used[$kw])) {
                    continue;
                }
                $full = (strpos($url, 'http') === 0) ? $url : home_url($url);
                if (untrailingslashit($full) === $self) {
                    continue;
                }
                $re = '/(?<![\p{L}\p{N}])(' . preg_quote($kw, '/') . ')(?![\p{L}\p{N}])/u';
                if (preg_match($re, $p)) {
                    $parts[$i] = preg_replace($re, '<a href="' . esc_url($full) . '">$1</a>', $p, 1);
                    $p = $parts[$i];
                    $used[$kw] = true;
                    $done++;
                }
            }
        }
        return implode('', $parts);
    } catch (\Throwable $e) {
        return $content;
    }
}

/* ==========================================================================
 * 9. KABAR TERBARU OTOMATIS  —  shortcode [visaku_news limit="6"]
 *    Mengambil daftar kabar KITAS/visa dari visaku.net (diperbarui otomatis tiap 6 jam).
 * ========================================================================== */
add_shortcode('visaku_news', 'vrx_news_shortcode');

/* Sisipkan blok kabar otomatis di akhir isi halaman beranda (sekali, hanya konten utama halaman statis). */
add_filter('the_content', 'vrx_auto_news', 40);
function vrx_auto_news($content)
{
    static $done = false;
    try {
        if ($done || !is_front_page() || !is_singular()) {
            return $content;
        }
        if (get_the_ID() !== get_queried_object_id()) {
            return $content;
        }
        $s = vrx_site();
        if (empty($s['auto_news']) || strpos($content, 'vsk-news') !== false) {
            return $content;
        }
        $block = vrx_news_shortcode(array());
        if ($block === '') {
            return $content;
        }
        $done = true;
        return $content . "\n" . $block;
    } catch (\Throwable $e) {
        return $content;
    }
}
function vrx_news_css()
{
    static $printed = false;
    if ($printed) {
        return '';
    }
    $printed = true;
    return '<style id="vsk-news-css">'
        . '.vsk-news{box-sizing:border-box!important;width:calc(100% - 32px)!important;max-width:1100px!important;margin:44px auto!important;padding:26px 28px!important;background:#fff!important;border:1px solid #e3e8f0!important;border-radius:16px!important;box-shadow:0 8px 28px rgba(15,27,45,.07)!important;color:#0f1b2d!important;text-align:left!important;clear:both}'
        . '.vsk-news *{box-sizing:border-box}'
        . '.vsk-news h3{margin:0 0 6px!important;padding:0 0 0 14px!important;border-left:4px solid #f5c518!important;font-size:1.3rem!important;line-height:1.3!important;color:#0f1b2d!important;font-weight:700!important}'
        . '.vsk-news ul{list-style:none!important;margin:0!important;padding:0!important}'
        . '.vsk-news li{list-style:none!important;display:block!important;margin:0!important;padding:13px 0!important;border-top:1px solid #edf0f5!important;background:none!important}'
        . '.vsk-news li:first-child{border-top:0!important}'
        . '.vsk-news li::before,.vsk-news li::after{content:none!important;display:none!important}'
        . '.vsk-news li a{display:block;color:#0f1b2d!important;font-weight:600!important;font-size:1rem!important;line-height:1.45!important;text-decoration:none!important}'
        . '.vsk-news li a:hover{color:#a8740a!important;text-decoration:underline!important}'
        . '.vsk-news li small{display:block;margin-top:3px;color:#6b778c!important;font-size:.82rem!important;line-height:1.4}'
        . '.vsk-news p{margin:12px 0 0!important}'
        . '.vsk-news p a{display:inline-block;padding:8px 18px;border-radius:999px;background:#0f1b2d!important;color:#fff!important;font-weight:600;font-size:.9rem;text-decoration:none!important}'
        . '.vsk-news p a:hover{background:#1b2b45!important}'
        . '@media(max-width:600px){.vsk-news{width:calc(100% - 24px)!important;margin:28px auto!important;padding:20px 16px!important}.vsk-news h3{font-size:1.15rem!important}}'
        . '</style>';
}
function vrx_news_ok($it, $lang)
{
    $t = isset($it['t']) ? (string) $it['t'] : '';
    $s = isset($it['s']) ? (string) $it['s'] : '';
    if (!isset($it['l'], $it['u']) || $it['l'] !== $lang || strlen($t) < 25) {
        return false;
    }
    if (preg_match('~https?://|www\.|tinyurl|bit\.ly~i', $t)) {
        return false;
    }
    if (preg_match('~facebook|instagram|tiktok|youtube|twitter|reddit|pinterest|linkedin|whatsapp|telegram~i', $s)) {
        return false;
    }
    $indo  = preg_match('~indonesia|bali\b|jakarta|batam|lombok|surabaya|bandung|yogya|jogja|labuan bajo|nusa |ubud|canggu|sulawesi|papua|kalimantan|sumatra|jawa\b|java\b|ditjen|imigrasi|nusantara|\bikn\b|\bkitas\b|\bkitap\b|\bitas\b|\bitap\b|rptka|\bwna\b~i', $t);
    $other = preg_match('~korea|filipina|philippin|portugal|thailand|malaysia|singapura|singapore|vietnam|jepang|japan|australia|amerika|inggris|\buk\b|schengen|eropa|europe|china|tiongkok|\bindia\b|dubai|\buae\b|spanyol|spain|greece|yunani|turkey|turki|canada|kanada|mexico|brazil|new zealand|selandia~i', $t);
    if ($other && !$indo) {
        return false;
    }
    if (preg_match('~turis indonesia|wisatawan indonesia|warga indonesia|indonesian (tourists?|travell?ers|citizens|passport)|bagi (warga|turis|wisatawan) indonesia|paspor indonesia~i', $t)) {
        return false;
    }
    if ($lang === 'en' && !$indo && !preg_match('~antara|jakarta (post|globe)|bali (times|sun)|indo bali|coconuts|tempo|kompas|detik|imigrasi|kemenkumham|cnbc indonesia|bisnis~i', $s)) {
        return false;
    }
    return true;
}
function vrx_news_date($d, $lang)
{
    $ts = strtotime($d . ' 12:00:00');
    if (!$ts) {
        return $d;
    }
    $id = array('Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des');
    $en = array('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec');
    $m  = (int) gmdate('n', $ts) - 1;
    return $lang === 'en' ? $en[$m] . ' ' . gmdate('j, Y', $ts) : gmdate('j', $ts) . ' ' . $id[$m] . ' ' . gmdate('Y', $ts);
}
function vrx_news_shortcode($atts)
{
    try {
        $c = vrx_common();
        $s = vrx_site();
        $a = shortcode_atts(array('limit' => 6, 'lang' => $s['news_lang'], 'title' => ''), $atts);
        $items = get_transient('vrx_news');
        if (!is_array($items)) {
            $r = wp_remote_get($c['news_feed'], array('timeout' => 6));
            $items = array();
            if (!is_wp_error($r) && wp_remote_retrieve_response_code($r) === 200) {
                $d = json_decode(wp_remote_retrieve_body($r), true);
                if (is_array($d) && isset($d['items']) && is_array($d['items'])) {
                    $items = $d['items'];
                }
            }
            set_transient('vrx_news', $items, 6 * HOUR_IN_SECONDS);
        }
        $lang = ($a['lang'] === 'en') ? 'en' : 'id';
        $out  = '';
        $n = 0;
        foreach ($items as $it) {
            if (!vrx_news_ok($it, $lang)) {
                continue;
            }
            $t = (string) $it['t'];
            if (function_exists('mb_strimwidth')) {
                $t = mb_strimwidth($t, 0, 120, '…', 'UTF-8');
            }
            $out .= '<li><a href="' . esc_url($it['u']) . '" target="_blank" rel="nofollow noopener">' . esc_html($t) . '</a><small>' . esc_html($it['s']) . ' · ' . esc_html(vrx_news_date($it['d'], $lang)) . '</small></li>';
            if (++$n >= (int) $a['limit']) {
                break;
            }
        }
        if ($out === '') {
            return '';
        }
        $title = $a['title'] !== '' ? $a['title'] : (($lang === 'en') ? 'Latest KITAS & visa news' : 'Kabar terbaru KITAS & visa');
        $more  = ($lang === 'en') ? 'https://visaku.net/en/berita/index.html' : 'https://visaku.net/berita/index.html';
        return vrx_news_css() . '<section class="vsk-news"><h3>' . esc_html($title) . '</h3><ul>' . $out . '</ul><p><a href="' . esc_url($more) . '" target="_blank" rel="noopener">' . (($lang === 'en') ? 'See all updates' : 'Lihat semua kabar') . ' &rarr;</a></p></section>';
    } catch (\Throwable $e) {
        return '';
    }
}

} // akhir guard VRX_LOADED (anti deklarasi ganda)
