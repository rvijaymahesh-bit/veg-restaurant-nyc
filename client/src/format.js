export const money = (v) => `${v < 0 ? '-' : ''}$${Math.abs(Math.round(v)).toLocaleString('en-US')}`
export const compact = (v) => {
  const a = Math.abs(v)
  const s = a >= 1e6 ? `${(a / 1e6).toFixed(2)}M` : a >= 1e3 ? `${Math.round(a / 1e3)}k` : `${Math.round(a)}`
  return `${v < 0 ? '-' : ''}$${s}`
}

const toDataUrl = async (src) => {
  const blob = await (await fetch(src)).blob()
  return new Promise((done) => {
    const reader = new FileReader()
    reader.onload = () => done(reader.result)
    reader.readAsDataURL(blob)
  })
}

export async function downloadSvg(el, name) {
  const svg = el.querySelector('svg').cloneNode(true)
  svg.setAttribute('xmlns', 'http://www.w3.org/2000/svg')
  // Embed photos so the downloaded file is complete on its own.
  for (const image of svg.querySelectorAll('image')) image.setAttribute('href', await toDataUrl(image.getAttribute('href')))
  const url = URL.createObjectURL(new Blob([svg.outerHTML], { type: 'image/svg+xml' }))
  Object.assign(document.createElement('a'), { href: url, download: `${name}.svg` }).click()
  URL.revokeObjectURL(url)
}
