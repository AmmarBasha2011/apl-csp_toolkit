"""مولّد تلقائياً — مكتبة csp_toolkit لـ APL.

مكتبة csp_toolkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية csp_toolkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CSP_TOOLKIT_FUNCS = {
    "كسب_تولكيت_اناليزير_اناليز": "csp_toolkit.analyzer.analyze",
    "كسب_تولكيت_اناليزير_اناليز_هيدير": "csp_toolkit.analyzer.analyze_header",
    "كسب_تولكيت_اناليزير_سكور_بوليسي": "csp_toolkit.analyzer.score_policy",
    "كسب_تولكيت_اوتبوت_فورمات_بوليسي_سوماري": "csp_toolkit.output.format_policy_summary",
    "كسب_تولكيت_اوتبوت_فورمات_جراد": "csp_toolkit.output.format_grade",
    "كسب_تولكيت_اوتبوت_فورمات_سيكوريتي_هيديرس": "csp_toolkit.output.format_security_headers",
    "كسب_تولكيت_اوتبوت_فورمات_فيندينجس_جسون": "csp_toolkit.output.format_findings_json",
    "كسب_تولكيت_اوتبوت_فورمات_فيندينجس_ديتيل": "csp_toolkit.output.format_findings_detail",
    "كسب_تولكيت_اوتبوت_فورمات_فيندينجس_ريتش": "csp_toolkit.output.format_findings_rich",
    "كسب_تولكيت_اوتبوت_فورمات_هاردين_نتيجة": "csp_toolkit.output.format_harden_result",
    "كسب_تولكيت_اوتبوت_فورمات_يكسبلاناتيون": "csp_toolkit.output.format_explanation",
    "كسب_تولكيت_بارسير_بارس": "csp_toolkit.parser.parse",
    "كسب_تولكيت_بارسير_بارس_ميتا": "csp_toolkit.parser.parse_meta",
    "كسب_تولكيت_باسيلين_باسيلين": "csp_toolkit.baseline.Baseline",
    "كسب_تولكيت_باسيلين_باسيلين_إلى_قاموس": "csp_toolkit.baseline.Baseline.to_dict",
    "كسب_تولكيت_باسيلين_باسيلين_خطأ": "csp_toolkit.baseline.BaselineError",
    "كسب_تولكيت_باسيلين_باسيلين_فروم_قاموس": "csp_toolkit.baseline.Baseline.from_dict",
    "كسب_تولكيت_باسيلين_باسيلين_ينتري": "csp_toolkit.baseline.BaselineEntry",
    "كسب_تولكيت_باسيلين_باسيلين_ينتري_إلى_قاموس": "csp_toolkit.baseline.BaselineEntry.to_dict",
    "كسب_تولكيت_باسيلين_باسيلين_ينتري_فروم_قاموس": "csp_toolkit.baseline.BaselineEntry.from_dict",
    "كسب_تولكيت_باسيلين_حدّث": "csp_toolkit.baseline.update",
    "كسب_تولكيت_باسيلين_حمّل": "csp_toolkit.baseline.load",
    "كسب_تولكيت_باسيلين_ساف": "csp_toolkit.baseline.save",
    "كسب_تولكيت_باسيلين_فيندينج_ريكورد": "csp_toolkit.baseline.finding_record",
    "كسب_تولكيت_باسيلين_كومبار": "csp_toolkit.baseline.compare",
    "كسب_تولكيت_باسيلين_كومباريسون": "csp_toolkit.baseline.Comparison",
    "كسب_تولكيت_باسيلين_كومباريسون_ريجريسيونس": "csp_toolkit.baseline.Comparison.regressions",
    "كسب_تولكيت_باسيلين_ينتري_فور_بوليسي": "csp_toolkit.baseline.entry_for_policy",
    "كسب_تولكيت_بروبيس_اناليز_ريبورت_وري": "csp_toolkit.probes.analyze_report_uri",
    "كسب_تولكيت_بروبيس_تشيك_هيدير_ينجيكتيون": "csp_toolkit.probes.check_header_injection",
    "كسب_تولكيت_بروبيس_ديتيكت_نونك_ريوس": "csp_toolkit.probes.detect_nonce_reuse",
    "كسب_تولكيت_بروبيس_ريبورت_وري_نتيجة": "csp_toolkit.probes.ReportUriResult",
    "كسب_تولكيت_بروبيس_نونك_ريوس_ستاتوس": "csp_toolkit.probes.NonceReuseStatus",
    "كسب_تولكيت_بروبيس_نونك_ريوس_نتيجة": "csp_toolkit.probes.NonceReuseResult",
    "كسب_تولكيت_بروبيس_هيدير_ينجيكتيون_نتيجة": "csp_toolkit.probes.HeaderInjectionResult",
    "كسب_تولكيت_بيباس_بروب_جسونب_يندبوينت": "csp_toolkit.bypass.probe_jsonp_endpoint",
    "كسب_تولكيت_بيباس_تشيك_دومين_جادجيتس": "csp_toolkit.bypass.check_domain_gadgets",
    "كسب_تولكيت_بيباس_تشيك_دومين_جسونب": "csp_toolkit.bypass.check_domain_jsonp",
    "كسب_تولكيت_بيباس_جد_بيباسيس": "csp_toolkit.bypass.find_bypasses",
    "كسب_تولكيت_بيباس_جد_بيباسيس_هيدير": "csp_toolkit.bypass.find_bypasses_header",
    "كسب_تولكيت_تراكير_تشيك_يفولوتيون": "csp_toolkit.tracker.check_evolution",
    "كسب_تولكيت_تراكير_حمّل_هيستوري": "csp_toolkit.tracker.load_history",
    "كسب_تولكيت_تراكير_خذ_سنابشوت": "csp_toolkit.tracker.take_snapshot",
    "كسب_تولكيت_تراكير_ساف_سنابشوت": "csp_toolkit.tracker.save_snapshot",
    "كسب_تولكيت_تراكير_سنابشوت": "csp_toolkit.tracker.Snapshot",
    "كسب_تولكيت_تراكير_سنابشوت_إلى_قاموس": "csp_toolkit.tracker.Snapshot.to_dict",
    "كسب_تولكيت_تراكير_سنابشوت_فروم_قاموس": "csp_toolkit.tracker.Snapshot.from_dict",
    "كسب_تولكيت_تراكير_يفولوتيون_اليرت": "csp_toolkit.tracker.EvolutionAlert",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير": "csp_toolkit.generator.CSPBuilder",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_أضف_ديريكتيف": "csp_toolkit.generator.CSPBuilder.add_directive",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_أضف_ساورك": "csp_toolkit.generator.CSPBuilder.add_source",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_احذف_ديريكتيف": "csp_toolkit.generator.CSPBuilder.remove_directive",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_احذف_ساورك": "csp_toolkit.generator.CSPBuilder.remove_source",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_انسخ": "csp_toolkit.generator.CSPBuilder.copy",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد": "csp_toolkit.generator.CSPBuilder.build",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد_اباتش": "csp_toolkit.generator.CSPBuilder.build_apache",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد_ميتا": "csp_toolkit.generator.CSPBuilder.build_meta",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد_نجينكس": "csp_toolkit.generator.CSPBuilder.build_nginx",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_بيرميسيف": "csp_toolkit.generator.CSPBuilder.permissive",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_صارم": "csp_toolkit.generator.CSPBuilder.strict",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_ضبط_ريبورت_إلى": "csp_toolkit.generator.CSPBuilder.set_report_to",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_ضبط_ريبورت_وري": "csp_toolkit.generator.CSPBuilder.set_report_uri",
    "كسب_تولكيت_جينيراتور_CSP_بويلدير_موديرات": "csp_toolkit.generator.CSPBuilder.moderate",
    "كسب_تولكيت_ديسكوفير_جينيرات_كسب": "csp_toolkit.discover.generate_csp",
    "كسب_تولكيت_ديسكوفير_ديسكوفير_ريساورسيس": "csp_toolkit.discover.discover_resources",
    "كسب_تولكيت_ديسكوفير_ديسكوفيريد_ريساورسيس": "csp_toolkit.discover.DiscoveredResources",
    "كسب_تولكيت_ديسكوفير_ديسكوفيريد_ريساورسيس_إلى_قاموس": "csp_toolkit.discover.DiscoveredResources.to_dict",
    "كسب_تولكيت_ديسكوفير_ينلين_كونتينت": "csp_toolkit.discover.InlineContent",
    "كسب_تولكيت_ديف_بوليسي_ديف": "csp_toolkit.diff.PolicyDiff",
    "كسب_تولكيت_ديف_ديريكتيف_تشانج": "csp_toolkit.diff.DirectiveChange",
    "كسب_تولكيت_ديف_ديف_بوليسيس": "csp_toolkit.diff.diff_policies",
    "كسب_تولكيت_ديف_ديف_هيديرس": "csp_toolkit.diff.diff_headers",
    "كسب_تولكيت_سكانير_ريسولتس_إلى_جسون": "csp_toolkit.scanner.results_to_json",
    "كسب_تولكيت_سكانير_ريسولتس_إلى_كسف": "csp_toolkit.scanner.results_to_csv",
    "كسب_تولكيت_سكانير_سكان_نتيجة": "csp_toolkit.scanner.ScanResult",
    "كسب_تولكيت_سكانير_سكان_ورل": "csp_toolkit.scanner.scan_url",
    "كسب_تولكيت_سكانير_سكان_ورلس": "csp_toolkit.scanner.scan_urls",
    "كسب_تولكيت_سوبدومين_تشيك_سوبدومينس": "csp_toolkit.subdomain.check_subdomains",
    "كسب_تولكيت_سوبدومين_سوبدومين_نتيجة": "csp_toolkit.subdomain.SubdomainResult",
    "كسب_تولكيت_فيتشير_فيتش_كسب": "csp_toolkit.fetcher.fetch_csp",
    "كسب_تولكيت_فيتشير_فيتش_نتيجة": "csp_toolkit.fetcher.FetchResult",
    "كسب_تولكيت_فيولاتيونس_بارس_فيولاتيونس_جسون": "csp_toolkit.violations.parse_violations_json",
    "كسب_تولكيت_فيولاتيونس_بويلد_باتشيد_كسب": "csp_toolkit.violations.build_patched_csp",
    "كسب_تولكيت_فيولاتيونس_جمّع_فيولاتيونس": "csp_toolkit.violations.group_violations",
    "كسب_تولكيت_فيولاتيونس_سوجيست_فيولاتيون_فيكسيس": "csp_toolkit.violations.suggest_violation_fixes",
    "كسب_تولكيت_فيولاتيونس_فيولاتيونس_سوماري_جسون": "csp_toolkit.violations.violations_summary_json",
    "كسب_تولكيت_فيولاتيونس_ي_ينهانك_فيولاتيونس": "csp_toolkit.violations.ai_enhance_violations",
    "كسب_تولكيت_موديلس_بوليسي": "csp_toolkit.models.Policy",
    "كسب_تولكيت_موديلس_بوليسي_جلب_ديريكتيف": "csp_toolkit.models.Policy.get_directive",
    "كسب_تولكيت_موديلس_بوليسي_ريسولف": "csp_toolkit.models.Policy.resolve",
    "كسب_تولكيت_موديلس_بوليسي_فالباك_سلسلة": "csp_toolkit.models.Policy.fallback_chain",
    "كسب_تولكيت_موديلس_بوليسي_يفيكتيف_ديريكتيف": "csp_toolkit.models.Policy.effective_directive",
    "كسب_تولكيت_موديلس_بوليسي_يفيكتيف_ساورسيس": "csp_toolkit.models.Policy.effective_sources",
    "كسب_تولكيت_موديلس_بوليسي_يملك_ديريكتيف": "csp_toolkit.models.Policy.has_directive",
    "كسب_تولكيت_موديلس_ديريكتيف": "csp_toolkit.models.Directive",
    "كسب_تولكيت_موديلس_ديريكتيف_ساورسيس_من_نوع": "csp_toolkit.models.Directive.sources_of_type",
    "كسب_تولكيت_موديلس_ديريكتيف_فروم_توكينس": "csp_toolkit.models.Directive.from_tokens",
    "كسب_تولكيت_موديلس_ديريكتيف_هوست_ساورسيس": "csp_toolkit.models.Directive.host_sources",
    "كسب_تولكيت_موديلس_ديريكتيف_يملك_ساورك": "csp_toolkit.models.Directive.has_source",
    "كسب_تولكيت_موديلس_ساورك": "csp_toolkit.models.Source",
    "كسب_تولكيت_موديلس_ساورك_فروم_نص": "csp_toolkit.models.Source.from_string",
    "كسب_تولكيت_موديلس_ساورك_نوع": "csp_toolkit.models.SourceType",
    "كسب_تولكيت_موديلس_سيفيريتي": "csp_toolkit.models.Severity",
    "كسب_تولكيت_موديلس_فيندينج": "csp_toolkit.models.Finding",
    "كسب_تولكيت_موديلس_كلاسيفي_ساورك": "csp_toolkit.models.classify_source",
    "كسب_تولكيت_هاردين_تشانج": "csp_toolkit.harden.Change",
    "كسب_تولكيت_هاردين_هاردين_بوليسي": "csp_toolkit.harden.harden_policy",
    "كسب_تولكيت_هاردين_هاردين_جسون": "csp_toolkit.harden.harden_json",
    "كسب_تولكيت_هاردين_هاردين_نتيجة": "csp_toolkit.harden.HardenResult",
    "كسب_تولكيت_يفيكتيف_كومبين_بوليسيس": "csp_toolkit.effective.combine_policies",
    "كسب_تولكيت_يفيكتيف_كومبين_ينفورسيد_هيدير_بوليسيس": "csp_toolkit.effective.combine_enforced_header_policies",
    "كسب_تولكيت_يكسبلين_ريسولوتيون": "csp_toolkit.explain.Resolution",
    "كسب_تولكيت_يكسبلين_يكسبلين_بوليسي": "csp_toolkit.explain.explain_policy",
    "كسب_تولكيت_يكسبلين_يكسبلين_جسون": "csp_toolkit.explain.explain_json",
    "كسب_تولكيت_يكسبورت_وبس_فورمات_فيندينجس_ساريف_جسون": "csp_toolkit.export_ops.format_findings_sarif_json",
    "كسب_تولكيت_يكسبورت_وبس_فورمات_فيندينجس_ستابل_جسون": "csp_toolkit.export_ops.format_findings_stable_json",
}

CSP_TOOLKIT_CONSTS = {
    "كسب_تولكيت_باسيلين_بوليسي_KEY": "csp_toolkit.baseline.POLICY_KEY",
    "كسب_تولكيت_باسيلين_ستشيما": "csp_toolkit.baseline.SCHEMA",
    "كسب_تولكيت_كلي_GATE_EXIT_CODE": "csp_toolkit.cli.GATE_EXIT_CODE",
    "كسب_تولكيت_كلي_بوليسي_KEY": "csp_toolkit.cli.POLICY_KEY",
}

IMPORT_MODULES = ['csp_toolkit', 'csp_toolkit.analyzer', 'csp_toolkit.baseline', 'csp_toolkit.bypass', 'csp_toolkit.cli', 'csp_toolkit.diff', 'csp_toolkit.discover', 'csp_toolkit.effective', 'csp_toolkit.explain', 'csp_toolkit.export_ops', 'csp_toolkit.fetcher', 'csp_toolkit.generator', 'csp_toolkit.harden', 'csp_toolkit.models', 'csp_toolkit.output', 'csp_toolkit.parser', 'csp_toolkit.probes', 'csp_toolkit.scanner', 'csp_toolkit.subdomain', 'csp_toolkit.tracker', 'csp_toolkit.violations']
IMPORT_CHECK = r"(?<![\w.])(?:csp_toolkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CSP_TOOLKIT_HELP = [
    "# csp_toolkit - مكتبة csp_toolkit للغة APL",
]

_CSP_TOOLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _csp_toolkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CSP_TOOLKIT_CONSTS:
        return CSP_TOOLKIT_CONSTS[word]
    if word in CSP_TOOLKIT_FUNCS:
        return CSP_TOOLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CSP_TOOLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CSP_TOOLKIT_TOKEN.sub(_csp_toolkit_replace, text)
