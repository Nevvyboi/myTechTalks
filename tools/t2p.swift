import Foundation
import CoreText
import CoreGraphics

//reads "font<TAB>size<TAB>tracking<TAB>text" lines, prints "width<TAB>pathdata"
func f(_ v: CGFloat) -> String {
    let s = String(format: "%.1f", Double(v))
    return s.hasSuffix(".0") ? String(s.dropLast(2)) : s
}
while let line = readLine() {
    let p = line.components(separatedBy: "\t")
    if p.count < 4 { continue }
    let size = CGFloat(Double(p[1])!)
    let track = CGFloat(Double(p[2])!)
    let font = CTFontCreateWithName(p[0] as CFString, size, nil)
    let chars = Array(p[3].utf16)
    var glyphs = [CGGlyph](repeating: 0, count: chars.count)
    CTFontGetGlyphsForCharacters(font, chars, &glyphs, chars.count)
    var adv = [CGSize](repeating: .zero, count: chars.count)
    CTFontGetAdvancesForGlyphs(font, .horizontal, glyphs, &adv, chars.count)
    var x: CGFloat = 0
    var d = ""
    for i in 0..<chars.count {
        var t = CGAffineTransform(translationX: x, y: 0).scaledBy(x: 1, y: -1)
        t = CGAffineTransform(a: 1, b: 0, c: 0, d: -1, tx: x, ty: 0)
        if let path = CTFontCreatePathForGlyph(font, glyphs[i], &t) {
            path.applyWithBlock { e in
                let el = e.pointee
                let pt = el.points
                switch el.type {
                case .moveToPoint: d += "M\(f(pt[0].x)) \(f(pt[0].y))"
                case .addLineToPoint: d += "L\(f(pt[0].x)) \(f(pt[0].y))"
                case .addQuadCurveToPoint: d += "Q\(f(pt[0].x)) \(f(pt[0].y)) \(f(pt[1].x)) \(f(pt[1].y))"
                case .addCurveToPoint: d += "C\(f(pt[0].x)) \(f(pt[0].y)) \(f(pt[1].x)) \(f(pt[1].y)) \(f(pt[2].x)) \(f(pt[2].y))"
                case .closeSubpath: d += "Z"
                @unknown default: break
                }
            }
        }
        x += adv[i].width + track
    }
    print("\(f(x - track))\t\(d)")
}
