import Foundation
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

//crops a photo, turns it into an ink / accent / paper duotone and writes a jpeg
//usage: duotone src out x y w h outW outH gamma ink mid paper quality   (w = 0 means centre crop)
let a = CommandLine.arguments
guard a.count == 14 else { fputs("duotone: wrong number of arguments\n", stderr); exit(2) }
func rgb(_ hex: String) -> [Double] {
    let v = UInt32(hex.dropFirst(), radix: 16) ?? 0
    return [Double((v >> 16) & 255), Double((v >> 8) & 255), Double(v & 255)]
}
guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: a[1]) as CFURL, nil),
      var img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { fputs("duotone: cannot read \(a[1])\n", stderr); exit(1) }
let outW = Int(a[7])!, outH = Int(a[8])!
var crop = CGRect(x: Double(a[3])!, y: Double(a[4])!, width: Double(a[5])!, height: Double(a[6])!)
if crop.width == 0 {
    let iw = Double(img.width), ih = Double(img.height), want = Double(outW) / Double(outH)
    let cw = min(iw, ih * want), ch = min(ih, iw / want)
    crop = CGRect(x: (iw - cw) / 2, y: (ih - ch) / 2, width: cw, height: ch)
}
if let c = img.cropping(to: crop) { img = c }
let cs = CGColorSpace(name: CGColorSpace.sRGB)!
let ctx = CGContext(data: nil, width: outW, height: outH, bitsPerComponent: 8, bytesPerRow: outW * 4, space: cs,
                    bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
ctx.interpolationQuality = .high
//cover fit, so a crop with a different shape is trimmed and never stretched
let s = max(Double(outW) / Double(img.width), Double(outH) / Double(img.height))
let dw = Double(img.width) * s, dh = Double(img.height) * s
ctx.draw(img, in: CGRect(x: (Double(outW) - dw) / 2, y: (Double(outH) - dh) / 2, width: dw, height: dh))
let px = ctx.data!.bindMemory(to: UInt8.self, capacity: outW * outH * 4)
let n = outW * outH
var gray = [UInt8](repeating: 0, count: n)
var hist = [Int](repeating: 0, count: 256)
for i in 0..<n {
    let g = 0.2126 * Double(px[i * 4]) + 0.7152 * Double(px[i * 4 + 1]) + 0.0722 * Double(px[i * 4 + 2])
    gray[i] = UInt8(max(0, min(255, g.rounded())))
    hist[Int(gray[i])] += 1
}
//stretch the levels, dropping the darkest 2% and the brightest 1%
var lo = 0, hi = 255, acc = 0
while lo < 254 && acc + hist[lo] < n * 2 / 100 { acc += hist[lo]; lo += 1 }
acc = 0
while hi > lo + 1 && acc + hist[hi] < n / 100 { acc += hist[hi]; hi -= 1 }
let gamma = Double(a[9])!
let ink = rgb(a[10]), mid = rgb(a[11]), paper = rgb(a[12])
func sig(_ x: Double) -> Double { 1 / (1 + exp(-4 * (x - 0.48))) }
var lut = [[UInt8]](repeating: [0, 0, 0], count: 256)
for v in 0..<256 {
    var x = max(0, min(1, Double(v - lo) / Double(hi - lo)))
    x = pow(x, 1 / gamma)
    x = (sig(x) - sig(0)) / (sig(1) - sig(0))
    for c in 0..<3 {
        let y = x < 0.5 ? ink[c] + (mid[c] - ink[c]) * x * 2 : mid[c] + (paper[c] - mid[c]) * (x - 0.5) * 2
        lut[v][c] = UInt8(max(0, min(255, y.rounded())))
    }
}
for i in 0..<n {
    let l = lut[Int(gray[i])]
    px[i * 4] = l[0]; px[i * 4 + 1] = l[1]; px[i * 4 + 2] = l[2]
}
guard let out = ctx.makeImage(),
      let dst = CGImageDestinationCreateWithURL(URL(fileURLWithPath: a[2]) as CFURL, UTType.jpeg.identifier as CFString, 1, nil)
else { fputs("duotone: cannot write \(a[2])\n", stderr); exit(1) }
CGImageDestinationAddImage(dst, out, [kCGImageDestinationLossyCompressionQuality: Double(a[13])!] as CFDictionary)
if !CGImageDestinationFinalize(dst) { exit(1) }
