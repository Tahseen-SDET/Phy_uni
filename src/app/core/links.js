// Links to parts of the hosted site.
// The Python lab (JupyterLite) is built into the hosted site; from a downloaded file, use the hosted copy.
export const SITE_URL = 'https://tahseen-sdet.github.io/Phy_uni/';
const LAB_PATH = 'python/lab/index.html?path=Pocket_Uni_analysis.ipynb';
export const pythonLabUrl = () => (/^https?:$/.test(location.protocol) ? './' : SITE_URL) + LAB_PATH;
