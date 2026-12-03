# Locus 法律与隐私文档 / Legal & Privacy Documents

发布者：Jason（中国） · 联系邮箱：[zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)

当前版本与生效日期见 [manifest.json](manifest.json)。官方安装包免费使用；原创代码保留版权，参见 [LICENSE](../../LICENSE)。

| 文档 / Document | 中文 | English |
| --- | --- | --- |
| 使用条款与软件许可协议 / Terms of Use & License | [阅读](TERMS.zh-CN.md) | [Read](TERMS.md) |
| 投资与交易提醒风险披露声明 / Investment & Alert Risk Disclosure | [阅读](RISK.zh-CN.md) | [Read](RISK.md) |
| 隐私政策 / Privacy Policy | [阅读](PRIVACY.zh-CN.md) | [Read](PRIVACY.md) |
| 行情数据与第三方服务说明 / Market Data & Third-Party Services | [阅读](DATA_SOURCES.zh-CN.md) | [Read](DATA_SOURCES.md) |
| 第三方软件许可声明 / Third-Party Software Notices | [许可全文](../../THIRD_PARTY_NOTICES.md) | [Full notices](../../THIRD_PARTY_NOTICES.md) |

应用内通过「设置 → 法律声明与隐私政策」查看离线全文。首次启动显示核心要点概览与各正式文档入口，确认后仅在本机保存版本号与确认时间戳。文档版本发生实质更新后会再次提示。接受使用条款不构成对其他个人信息处理的概括同意。

In the app, open **Settings → Legal & Privacy** to read all bundled documents offline. First launch displays an executive summary and links to each full document. Only the acknowledgement version and timestamp are stored locally. Material version updates re-prompt automatically. Accepting the Terms is not blanket consent to other personal-data processing.

## 维护 / Maintenance

These Markdown files are imported directly into the app (`apps/desktop/src/legal/notices.ts`); do not maintain a second copy of the policy text inside a UI component. Update both languages together and bump `version` and `effectiveDate` in `manifest.json` and all eight documents for material changes. Keep the first-run overview summary accurate whenever storage, networking, push channels, backup, or monitoring capabilities change.

Note that the in-app Markdown renderer (`react-markdown`) uses standard CommonMark without `remark-gfm`; avoid Markdown pipe tables inside the eight bundled documents (`TERMS`, `RISK`, `PRIVACY`, `DATA_SOURCES`).

Any external URLs linked from the eight bundled documents must remain synchronized with the `opener:allow-open-url` allowlist in `apps/desktop/src-tauri/capabilities/default.json`.

## 发布前法律复核事项 / Legal review before publication

The notices describe the current implementation and the publisher's selected proprietary distribution model. They are not a legal opinion or certification that the product meets every jurisdiction's requirements.

- [LEGAL REVIEW REQUIRED] Confirm whether the publisher identification supplied here is sufficient in the intended markets, and whether an address, representative or additional notice is required. Do not invent such details.
- [LEGAL REVIEW REQUIRED] Review the software grant, consumer-rights savings clauses and financial-services classification against the actual functionality, marketing and any future charges. A disclaimer does not determine regulatory status.
- [LEGAL REVIEW REQUIRED] Verify each built-in data integration's permission to access, display, cache and use data in intended regions. BYOD and direct connections do not establish authorization.
- [LEGAL REVIEW REQUIRED] Review the privacy processing bases, international transfers, response process and retention practice for the publisher's actual support workflow. Do not promise encryption, an EU representative, transfer safeguards or automated deletion that have not been implemented.
- Have a qualified lawyer review the final policy before public distribution. This repository's technical checks do not perform that review.

Reference material used to prepare the notices: [PRC Personal Information Protection Law](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_f374e8245320413181742e6d1baf4366.html), [European Commission: data-processing obligations](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/obligations_en), [European Commission: lawful grounds](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/legal-grounds-processing-data_en), [EU consumer contracts](https://europa.eu/youreurope/business/selling-in-eu/consumer-contracts-guarantees/consumer-contracts/index_en.htm), [SEC: investment advisers](https://www.investor.gov/introduction-investing/getting-started/working-investment-professional/investment-advisers), [GitHub repository licensing](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).
