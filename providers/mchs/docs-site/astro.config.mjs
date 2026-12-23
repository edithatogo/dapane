import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightLinksValidator from 'starlight-links-validator';
import starlightVersions from 'starlight-versions';

const repository = process.env.GITHUB_REPOSITORY ?? 'edithatogo/dapane';
const [owner, repo] = repository.split('/');
const siteUrl =
  process.env.SITE_URL ?? `https://${owner}.github.io/${repo}/mchs/`;
const siteBase = process.env.SITE_BASE ?? `/${repo}/mchs/`;

// Relocate only current source links at render time. Versioned identifiers,
// original issue/release URLs and pinned commit links keep their source meaning.
const providerRoot = new URL('../', import.meta.url);
function receivingSourceLinks() {
  return {
    name: 'mchs-receiving-source-links',
    hooks: {
      'astro:build:done': ({ dir }) => {
        // Reuse the existing provider logo for Starlight's default favicon.
        const favicon = new URL('favicon.svg', dir);
        if (!existsSync(favicon)) {
          copyFileSync(new URL('./src/assets/logo.svg', import.meta.url), favicon);
        }
        // The versions selector links to /404/, while Astro emits 404.html.
        mkdirSync(new URL('404/', dir), { recursive: true });
        copyFileSync(new URL('404.html', dir), new URL('404/index.html', dir));
        const hasRenderedTarget = (target) => {
          if (!target.pathname.startsWith(dir.pathname)) return false;
          const resolved = target.pathname.endsWith('/') ? new URL('index.html', target) : target;
          return existsSync(fileURLToPath(resolved));
        };
        const visit = (directory) => {
          for (const entry of readdirSync(directory, { withFileTypes: true })) {
            const file = new URL(entry.name, directory);
            if (entry.isSymbolicLink()) throw new Error('Unexpected rendered documentation symlink');
            if (entry.isDirectory()) {
              visit(new URL(`${entry.name}/`, directory));
            } else if (entry.isFile() && entry.name.endsWith('.html')) {
              const original = readFileSync(file, 'utf8');
              const movedSources = original.replace(
                /href="https:\/\/github\.com\/edithatogo\/(?:microcosting_healthservices|mchs)\/blob\/master\/(conductor\/[A-Za-z0-9_./-]+)(#[A-Za-z0-9_-]+)?"/g,
                (_match, sourcePath, fragment = '') => {
                  if (sourcePath.split('/').some((part) => part === '..' || part === '.' || part === '')) {
                    throw new Error('Unsafe migrated documentation source path');
                  }
                  if (!existsSync(fileURLToPath(new URL(sourcePath, providerRoot)))) {
                    throw new Error(`Missing migrated documentation source: ${sourcePath}`);
                  }
                  return `href="https://github.com/edithatogo/dapane/blob/main/providers/mchs/${sourcePath}${fragment}"`;
                },
              );
              const updated = movedSources.replace(
                /href="(\/(?!\/)[^"?#]*)([?#][^"]*)?"/g,
                (match, pathname, suffix = '') => {
                  if (pathname.startsWith(siteBase)) return match;
                  const relativePath = pathname.slice(1);
                  if (relativePath.split('/').some((part) => part === '..' || part === '.')) {
                    throw new Error('Unsafe documentation route');
                  }
                  const target = new URL(relativePath.endsWith('/') || !relativePath
                    ? `${relativePath}index.html` : relativePath, dir);
                  if (!existsSync(fileURLToPath(target))) {
                    throw new Error(`Missing documentation route: ${pathname}`);
                  }
                  return `href="${siteBase}${relativePath}${suffix}"`;
                },
              );
              const fixedRelativeLinks = updated.replace(
                /href="([^"#:/?][^"?#]*)([?#][^"]*)?"/g,
                (match, pathname, suffix = '') => {
                  if (pathname.includes(':')) return match;
                  if (hasRenderedTarget(new URL(pathname, file))) return match;
                  const adr = pathname.match(/^(?:\.\.\/)+docs\/adr\/([A-Za-z0-9_-]+\.md)$/);
                  if (adr) {
                    const sourcePath = `docs/adr/${adr[1]}`;
                    if (!existsSync(new URL(sourcePath, providerRoot))) {
                      throw new Error(`Missing migrated ADR: ${sourcePath}`);
                    }
                    return `href="https://github.com/edithatogo/dapane/blob/main/providers/mchs/${sourcePath}${suffix}"`;
                  }
                  // Relative links were authored beside source .mdx documents,
                  // whereas rendered routes introduce an extra index directory.
                  const target = new URL(pathname.replace(/\.mdx?$/, '/'), new URL('../', file));
                  if (!hasRenderedTarget(target)) {
                    throw new Error(`Missing relative documentation route: ${pathname}`);
                  }
                  return `href="${siteBase}${target.pathname.slice(dir.pathname.length)}${suffix}"`;
                },
              );
              if (fixedRelativeLinks !== original) writeFileSync(file, fixedRelativeLinks);
            }
          }
        };
        visit(dir);
      },
    },
  };
}

export default defineConfig({
  site: siteUrl,
  base: siteBase,
  integrations: [
    receivingSourceLinks(),
    starlightLinksValidator(),
    starlight({
      title: 'MCHS provider',
      description:
        'Versioned IHACPA calculator docs, archive coverage, and delivery guidance.',
      logo: {
        src: './src/assets/logo.svg',
      },
      customCss: ['./src/styles/custom.css'],
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/edithatogo/dapane/tree/main/providers/mchs',
        },
      ],
      editLink: {
        baseUrl:
          'https://github.com/edithatogo/dapane/edit/main/providers/mchs/docs-site/',
      },
      sidebar: [
        {
          label: 'Overview',
          items: ['index', 'versions', 'versions/2025', 'migration/legacy-docs'],
        },
        {
          label: 'Tutorials',
          items: [
            {
              label: 'Costing Studies',
              items: [
                'tutorials/costing-study-nwau-nep',
                'tutorials/costing-study-cost-vs-price',
                'tutorials/costing-study-stream-benchmarking',
              ],
            },
            {
              label: 'Integration Guides',
              items: [
                'tutorials/cli-file-interop',
                'tutorials/c-abi-consumers',
                'tutorials/typescript-wasm-browser-demo',
                'tutorials/julia-dataframes-arrow-costing-study',
                'tutorials/r-markdown-quarto-costing-study',
              ],
            },
          ],
        },
        {
          label: 'Reference',
          items: [
            'reference/calculators',
            'reference/glossary',
          ],
        },
        {
          label: 'Governance',
          items: [
            {
              label: 'Project',
              items: [
                'governance/product',
                'governance/tech-stack',
                'governance/workflow',
                'governance/validation-vocabulary',
                'governance/data-governance',
              ],
            },
            {
              label: 'Pipelines & Data',
              items: [
                'governance/formula-parameter-bundle-pipeline',
                'governance/ihacpa-source-scanner',
                'governance/reference-data-manifests',
                'governance/pricing-year-validation-gates',
                'governance/pricing-year-diff-tooling',
                'governance/coding-set-version-registry',
                'governance/ar-drg-icd-achi-acs-mapping-registry',
              ],
            },
            {
              label: 'Coverage & Contracts',
              items: [
                'governance/calculator-coverage',
                'governance/public-calculator-contract',
                'governance/source-archive',
                'governance/reference-generation',
                'governance/public-readiness',
              ],
            },
            {
              label: 'Bindings',
              items: [
                'governance/rust-core-architecture',
                'governance/polyglot-rust-core-roadmap',
                'governance/go-binding',
                'governance/kotlin-native-binding',
                'governance/csharp-dotnet-binding',
                'governance/web-and-power-platform-delivery',
                'governance/streamlit-delivery',
                'governance/downstream-packaging-plans',
              ],
            },
            {
              label: 'Operations',
              items: [
                'governance/release-policy',
                'governance/supply-chain-controls',
                'governance/power-platform-deployment-readiness',
                'governance/starlight-extensions',
              ],
            },
          ],
        },
      ],
      plugins: [
        starlightVersions({
          versions: [
            {
              slug: '2025',
              label: '2025',
            },
            {
              slug: '2026',
              label: '2026',
            },
          ],
        }),
      ],
    }),
  ],
});
