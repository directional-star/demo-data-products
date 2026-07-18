/**
 * CoCo data product plugin example.
 *
 * Safe by design: this plugin exposes metadata and local validation hints only.
 * It does not call networks, Snowflake, GitHub, dbt, or shell commands.
 */
export default {
  name: 'data-product-plugin',
  description: 'Local-only helper metadata for CoCo data product extensibility.',
  skills: ['data-product'],
  commands: ['data-product', 'data-product-plan', 'data-product-validate'],
  validation: {
    localOnly: true,
    scripts: [
      'python scripts/data-product-skills/validate-coco-extensibility.py',
      'python scripts/data-product-skills/validate-coco-skills.py',
      'python scripts/data-product-skills/validate-template-safety.py'
    ]
  }
};
