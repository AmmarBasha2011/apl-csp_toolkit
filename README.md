Last updated: 2026-12-04

# مكتبة csp_toolkit للغة APL

مكتبة csp_toolkit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `csp_toolkit`.

## التثبيت

```
عمار مكتبة تحميل csp_toolkit
```

أو من داخل مشروعك:

```apl
استورد csp_toolkit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `csp_toolkit`، فلازم تكون متسطبة:

```
pip install csp-toolkit
```

## الكلمات اللي بتضيفها

**120 عنصراً عربياً** (الدوال: 116، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسب_تولكيت_اناليزير_اناليز` | `csp_toolkit.analyzer.analyze` | دالة |
| `كسب_تولكيت_اناليزير_اناليز_هيدير` | `csp_toolkit.analyzer.analyze_header` | دالة |
| `كسب_تولكيت_اناليزير_سكور_بوليسي` | `csp_toolkit.analyzer.score_policy` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_بوليسي_سوماري` | `csp_toolkit.output.format_policy_summary` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_جراد` | `csp_toolkit.output.format_grade` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_سيكوريتي_هيديرس` | `csp_toolkit.output.format_security_headers` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_فيندينجس_جسون` | `csp_toolkit.output.format_findings_json` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_فيندينجس_ديتيل` | `csp_toolkit.output.format_findings_detail` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_فيندينجس_ريتش` | `csp_toolkit.output.format_findings_rich` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_هاردين_نتيجة` | `csp_toolkit.output.format_harden_result` | دالة |
| `كسب_تولكيت_اوتبوت_فورمات_يكسبلاناتيون` | `csp_toolkit.output.format_explanation` | دالة |
| `كسب_تولكيت_بارسير_بارس` | `csp_toolkit.parser.parse` | دالة |
| `كسب_تولكيت_بارسير_بارس_ميتا` | `csp_toolkit.parser.parse_meta` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين` | `csp_toolkit.baseline.Baseline` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين_إلى_قاموس` | `csp_toolkit.baseline.Baseline.to_dict` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين_خطأ` | `csp_toolkit.baseline.BaselineError` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين_فروم_قاموس` | `csp_toolkit.baseline.Baseline.from_dict` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين_ينتري` | `csp_toolkit.baseline.BaselineEntry` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين_ينتري_إلى_قاموس` | `csp_toolkit.baseline.BaselineEntry.to_dict` | دالة |
| `كسب_تولكيت_باسيلين_باسيلين_ينتري_فروم_قاموس` | `csp_toolkit.baseline.BaselineEntry.from_dict` | دالة |
| `كسب_تولكيت_باسيلين_حدّث` | `csp_toolkit.baseline.update` | دالة |
| `كسب_تولكيت_باسيلين_حمّل` | `csp_toolkit.baseline.load` | دالة |
| `كسب_تولكيت_باسيلين_ساف` | `csp_toolkit.baseline.save` | دالة |
| `كسب_تولكيت_باسيلين_فيندينج_ريكورد` | `csp_toolkit.baseline.finding_record` | دالة |
| `كسب_تولكيت_باسيلين_كومبار` | `csp_toolkit.baseline.compare` | دالة |
| `كسب_تولكيت_باسيلين_كومباريسون` | `csp_toolkit.baseline.Comparison` | دالة |
| `كسب_تولكيت_باسيلين_كومباريسون_ريجريسيونس` | `csp_toolkit.baseline.Comparison.regressions` | دالة |
| `كسب_تولكيت_باسيلين_ينتري_فور_بوليسي` | `csp_toolkit.baseline.entry_for_policy` | دالة |
| `كسب_تولكيت_بروبيس_اناليز_ريبورت_وري` | `csp_toolkit.probes.analyze_report_uri` | دالة |
| `كسب_تولكيت_بروبيس_تشيك_هيدير_ينجيكتيون` | `csp_toolkit.probes.check_header_injection` | دالة |
| `كسب_تولكيت_بروبيس_ديتيكت_نونك_ريوس` | `csp_toolkit.probes.detect_nonce_reuse` | دالة |
| `كسب_تولكيت_بروبيس_ريبورت_وري_نتيجة` | `csp_toolkit.probes.ReportUriResult` | دالة |
| `كسب_تولكيت_بروبيس_نونك_ريوس_ستاتوس` | `csp_toolkit.probes.NonceReuseStatus` | دالة |
| `كسب_تولكيت_بروبيس_نونك_ريوس_نتيجة` | `csp_toolkit.probes.NonceReuseResult` | دالة |
| `كسب_تولكيت_بروبيس_هيدير_ينجيكتيون_نتيجة` | `csp_toolkit.probes.HeaderInjectionResult` | دالة |
| `كسب_تولكيت_بيباس_بروب_جسونب_يندبوينت` | `csp_toolkit.bypass.probe_jsonp_endpoint` | دالة |
| `كسب_تولكيت_بيباس_تشيك_دومين_جادجيتس` | `csp_toolkit.bypass.check_domain_gadgets` | دالة |
| `كسب_تولكيت_بيباس_تشيك_دومين_جسونب` | `csp_toolkit.bypass.check_domain_jsonp` | دالة |
| `كسب_تولكيت_بيباس_جد_بيباسيس` | `csp_toolkit.bypass.find_bypasses` | دالة |
| `كسب_تولكيت_بيباس_جد_بيباسيس_هيدير` | `csp_toolkit.bypass.find_bypasses_header` | دالة |
| `كسب_تولكيت_تراكير_تشيك_يفولوتيون` | `csp_toolkit.tracker.check_evolution` | دالة |
| `كسب_تولكيت_تراكير_حمّل_هيستوري` | `csp_toolkit.tracker.load_history` | دالة |
| `كسب_تولكيت_تراكير_خذ_سنابشوت` | `csp_toolkit.tracker.take_snapshot` | دالة |
| `كسب_تولكيت_تراكير_ساف_سنابشوت` | `csp_toolkit.tracker.save_snapshot` | دالة |
| `كسب_تولكيت_تراكير_سنابشوت` | `csp_toolkit.tracker.Snapshot` | دالة |
| `كسب_تولكيت_تراكير_سنابشوت_إلى_قاموس` | `csp_toolkit.tracker.Snapshot.to_dict` | دالة |
| `كسب_تولكيت_تراكير_سنابشوت_فروم_قاموس` | `csp_toolkit.tracker.Snapshot.from_dict` | دالة |
| `كسب_تولكيت_تراكير_يفولوتيون_اليرت` | `csp_toolkit.tracker.EvolutionAlert` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير` | `csp_toolkit.generator.CSPBuilder` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_أضف_ديريكتيف` | `csp_toolkit.generator.CSPBuilder.add_directive` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_أضف_ساورك` | `csp_toolkit.generator.CSPBuilder.add_source` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_احذف_ديريكتيف` | `csp_toolkit.generator.CSPBuilder.remove_directive` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_احذف_ساورك` | `csp_toolkit.generator.CSPBuilder.remove_source` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_انسخ` | `csp_toolkit.generator.CSPBuilder.copy` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد` | `csp_toolkit.generator.CSPBuilder.build` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد_اباتش` | `csp_toolkit.generator.CSPBuilder.build_apache` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد_ميتا` | `csp_toolkit.generator.CSPBuilder.build_meta` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_بويلد_نجينكس` | `csp_toolkit.generator.CSPBuilder.build_nginx` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_بيرميسيف` | `csp_toolkit.generator.CSPBuilder.permissive` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_صارم` | `csp_toolkit.generator.CSPBuilder.strict` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_ضبط_ريبورت_إلى` | `csp_toolkit.generator.CSPBuilder.set_report_to` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_ضبط_ريبورت_وري` | `csp_toolkit.generator.CSPBuilder.set_report_uri` | دالة |
| `كسب_تولكيت_جينيراتور_CSP_بويلدير_موديرات` | `csp_toolkit.generator.CSPBuilder.moderate` | دالة |
| `كسب_تولكيت_ديسكوفير_جينيرات_كسب` | `csp_toolkit.discover.generate_csp` | دالة |
| `كسب_تولكيت_ديسكوفير_ديسكوفير_ريساورسيس` | `csp_toolkit.discover.discover_resources` | دالة |
| `كسب_تولكيت_ديسكوفير_ديسكوفيريد_ريساورسيس` | `csp_toolkit.discover.DiscoveredResources` | دالة |
| `كسب_تولكيت_ديسكوفير_ديسكوفيريد_ريساورسيس_إلى_قاموس` | `csp_toolkit.discover.DiscoveredResources.to_dict` | دالة |
| `كسب_تولكيت_ديسكوفير_ينلين_كونتينت` | `csp_toolkit.discover.InlineContent` | دالة |
| `كسب_تولكيت_ديف_بوليسي_ديف` | `csp_toolkit.diff.PolicyDiff` | دالة |
| `كسب_تولكيت_ديف_ديريكتيف_تشانج` | `csp_toolkit.diff.DirectiveChange` | دالة |
| `كسب_تولكيت_ديف_ديف_بوليسيس` | `csp_toolkit.diff.diff_policies` | دالة |
| `كسب_تولكيت_ديف_ديف_هيديرس` | `csp_toolkit.diff.diff_headers` | دالة |
| `كسب_تولكيت_سكانير_ريسولتس_إلى_جسون` | `csp_toolkit.scanner.results_to_json` | دالة |
| `كسب_تولكيت_سكانير_ريسولتس_إلى_كسف` | `csp_toolkit.scanner.results_to_csv` | دالة |
| `كسب_تولكيت_سكانير_سكان_نتيجة` | `csp_toolkit.scanner.ScanResult` | دالة |
| `كسب_تولكيت_سكانير_سكان_ورل` | `csp_toolkit.scanner.scan_url` | دالة |
| `كسب_تولكيت_سكانير_سكان_ورلس` | `csp_toolkit.scanner.scan_urls` | دالة |
| `كسب_تولكيت_سوبدومين_تشيك_سوبدومينس` | `csp_toolkit.subdomain.check_subdomains` | دالة |
| `كسب_تولكيت_سوبدومين_سوبدومين_نتيجة` | `csp_toolkit.subdomain.SubdomainResult` | دالة |
| `كسب_تولكيت_فيتشير_فيتش_كسب` | `csp_toolkit.fetcher.fetch_csp` | دالة |
| `كسب_تولكيت_فيتشير_فيتش_نتيجة` | `csp_toolkit.fetcher.FetchResult` | دالة |
| `كسب_تولكيت_فيولاتيونس_بارس_فيولاتيونس_جسون` | `csp_toolkit.violations.parse_violations_json` | دالة |
| `كسب_تولكيت_فيولاتيونس_بويلد_باتشيد_كسب` | `csp_toolkit.violations.build_patched_csp` | دالة |
| `كسب_تولكيت_فيولاتيونس_جمّع_فيولاتيونس` | `csp_toolkit.violations.group_violations` | دالة |
| `كسب_تولكيت_فيولاتيونس_سوجيست_فيولاتيون_فيكسيس` | `csp_toolkit.violations.suggest_violation_fixes` | دالة |
| `كسب_تولكيت_فيولاتيونس_فيولاتيونس_سوماري_جسون` | `csp_toolkit.violations.violations_summary_json` | دالة |
| `كسب_تولكيت_فيولاتيونس_ي_ينهانك_فيولاتيونس` | `csp_toolkit.violations.ai_enhance_violations` | دالة |
| `كسب_تولكيت_موديلس_بوليسي` | `csp_toolkit.models.Policy` | دالة |
| `كسب_تولكيت_موديلس_بوليسي_جلب_ديريكتيف` | `csp_toolkit.models.Policy.get_directive` | دالة |
| `كسب_تولكيت_موديلس_بوليسي_ريسولف` | `csp_toolkit.models.Policy.resolve` | دالة |
| `كسب_تولكيت_موديلس_بوليسي_فالباك_سلسلة` | `csp_toolkit.models.Policy.fallback_chain` | دالة |
| `كسب_تولكيت_موديلس_بوليسي_يفيكتيف_ديريكتيف` | `csp_toolkit.models.Policy.effective_directive` | دالة |
| `كسب_تولكيت_موديلس_بوليسي_يفيكتيف_ساورسيس` | `csp_toolkit.models.Policy.effective_sources` | دالة |
| `كسب_تولكيت_موديلس_بوليسي_يملك_ديريكتيف` | `csp_toolkit.models.Policy.has_directive` | دالة |
| `كسب_تولكيت_موديلس_ديريكتيف` | `csp_toolkit.models.Directive` | دالة |
| `كسب_تولكيت_موديلس_ديريكتيف_ساورسيس_من_نوع` | `csp_toolkit.models.Directive.sources_of_type` | دالة |
| `كسب_تولكيت_موديلس_ديريكتيف_فروم_توكينس` | `csp_toolkit.models.Directive.from_tokens` | دالة |
| `كسب_تولكيت_موديلس_ديريكتيف_هوست_ساورسيس` | `csp_toolkit.models.Directive.host_sources` | دالة |
| `كسب_تولكيت_موديلس_ديريكتيف_يملك_ساورك` | `csp_toolkit.models.Directive.has_source` | دالة |
| `كسب_تولكيت_موديلس_ساورك` | `csp_toolkit.models.Source` | دالة |
| `كسب_تولكيت_موديلس_ساورك_فروم_نص` | `csp_toolkit.models.Source.from_string` | دالة |
| `كسب_تولكيت_موديلس_ساورك_نوع` | `csp_toolkit.models.SourceType` | دالة |
| `كسب_تولكيت_موديلس_سيفيريتي` | `csp_toolkit.models.Severity` | دالة |
| `كسب_تولكيت_موديلس_فيندينج` | `csp_toolkit.models.Finding` | دالة |
| `كسب_تولكيت_موديلس_كلاسيفي_ساورك` | `csp_toolkit.models.classify_source` | دالة |
| `كسب_تولكيت_هاردين_تشانج` | `csp_toolkit.harden.Change` | دالة |
| `كسب_تولكيت_هاردين_هاردين_بوليسي` | `csp_toolkit.harden.harden_policy` | دالة |
| `كسب_تولكيت_هاردين_هاردين_جسون` | `csp_toolkit.harden.harden_json` | دالة |
| `كسب_تولكيت_هاردين_هاردين_نتيجة` | `csp_toolkit.harden.HardenResult` | دالة |
| `كسب_تولكيت_يفيكتيف_كومبين_بوليسيس` | `csp_toolkit.effective.combine_policies` | دالة |
| `كسب_تولكيت_يفيكتيف_كومبين_ينفورسيد_هيدير_بوليسيس` | `csp_toolkit.effective.combine_enforced_header_policies` | دالة |
| `كسب_تولكيت_يكسبلين_ريسولوتيون` | `csp_toolkit.explain.Resolution` | دالة |
| `كسب_تولكيت_يكسبلين_يكسبلين_بوليسي` | `csp_toolkit.explain.explain_policy` | دالة |
| `كسب_تولكيت_يكسبلين_يكسبلين_جسون` | `csp_toolkit.explain.explain_json` | دالة |
| `كسب_تولكيت_يكسبورت_وبس_فورمات_فيندينجس_ساريف_جسون` | `csp_toolkit.export_ops.format_findings_sarif_json` | دالة |
| `كسب_تولكيت_يكسبورت_وبس_فورمات_فيندينجس_ستابل_جسون` | `csp_toolkit.export_ops.format_findings_stable_json` | دالة |
| `كسب_تولكيت_باسيلين_بوليسي_KEY` | `csp_toolkit.baseline.POLICY_KEY` | ثابت |
| `كسب_تولكيت_باسيلين_ستشيما` | `csp_toolkit.baseline.SCHEMA` | ثابت |
| `كسب_تولكيت_كلي_GATE_EXIT_CODE` | `csp_toolkit.cli.GATE_EXIT_CODE` | ثابت |
| `كسب_تولكيت_كلي_بوليسي_KEY` | `csp_toolkit.cli.POLICY_KEY` | ثابت |
