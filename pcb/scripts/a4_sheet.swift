// Tile copies of the mirrored copper print on one A4 sheet, 1:1, for toner transfer.
//   swift pcb/scripts/a4_sheet.swift [input.pdf] [output.pdf]
// Defaults: pcb/carrier-copper-mirrored.pdf -> pcb/carrier-copper-mirrored-A4.pdf
// Each copy is the board outline plus 0.5 mm, cut from the KiCad print (vector, not rasterised).
// Uses only macOS CoreGraphics / CoreText, so no extra tools are needed.
import CoreGraphics
import CoreText
import Foundation

let here = URL(fileURLWithPath: CommandLine.arguments[0]).deletingLastPathComponent().deletingLastPathComponent()
let args = CommandLine.arguments
let inURL = URL(fileURLWithPath: args.count > 1 ? args[1] : here.appendingPathComponent("carrier-copper-mirrored.pdf").path)
let outURL = URL(fileURLWithPath: args.count > 2 ? args[2] : here.appendingPathComponent("carrier-copper-mirrored-A4.pdf").path)

let mm: CGFloat = 72.0 / 25.4
guard let doc = CGPDFDocument(inURL as CFURL), let page = doc.page(at: 1) else {
    FileHandle.standardError.write("can't open \(inURL.path)\n".data(using: .utf8)!); exit(1)
}
let media = page.getBoxRect(.mediaBox)

// ---- find the board: dark pixels in the band where KiCad plots the board (sheet Y 99-161.3 mm from the top)
let pxPerPt: CGFloat = 4.0                       // about 11 px per mm: catches the 0.1 mm outline
let W = Int(media.width * pxPerPt), H = Int(media.height * pxPerPt)
let gray = CGColorSpaceCreateDeviceGray()
guard let bmp = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: W,
                          space: gray, bitmapInfo: CGImageAlphaInfo.none.rawValue) else { exit(1) }
bmp.setFillColor(gray: 1, alpha: 1); bmp.fill(CGRect(x: 0, y: 0, width: W, height: H))
bmp.scaleBy(x: pxPerPt, y: pxPerPt); bmp.translateBy(x: -media.minX, y: -media.minY)
bmp.drawPDFPage(page)
let px = bmp.data!.bindMemory(to: UInt8.self, capacity: W * H)
let topBand = 99.0 * mm, botBand = 161.3 * mm     // distance from the top of the sheet, in points
var x0 = W, x1 = -1, y0 = H, y1 = -1
for r in 0..<H {                                   // memory row 0 is the top of the page
    let fromTop = CGFloat(r) / pxPerPt
    if fromTop < topBand || fromTop > botBand { continue }
    for c in 0..<W where px[r * W + c] < 128 {
        x0 = min(x0, c); x1 = max(x1, c); y0 = min(y0, r); y1 = max(y1, r)
    }
}
guard x1 > x0, y1 > y0 else { FileHandle.standardError.write("board not found\n".data(using: .utf8)!); exit(1) }
let pad = 0.5 * mm
// board box in PDF points (origin bottom-left)
let bx = CGFloat(x0) / pxPerPt + media.minX - pad
let bw = CGFloat(x1 - x0 + 1) / pxPerPt + 2 * pad
let by = media.height - CGFloat(y1 + 1) / pxPerPt + media.minY - pad
let bh = CGFloat(y1 - y0 + 1) / pxPerPt + 2 * pad
print(String(format: "board found: %.2f x %.2f mm (with 0.5 mm margin)", bw / mm, bh / mm))

// ---- A4 portrait, as many copies as fit with 4 mm gaps, leaving room for the footer
let A4 = CGRect(x: 0, y: 0, width: 210 * mm, height: 297 * mm)
let gap = 4.0 * mm, margin = 5.0 * mm, footer = 22.0 * mm
let cols = Int((A4.width - 2 * margin + gap) / (bw + gap))
let rows = Int((A4.height - 2 * margin - footer + gap) / (bh + gap))
let gridW = CGFloat(cols) * bw + CGFloat(cols - 1) * gap
let gridH = CGFloat(rows) * bh + CGFloat(rows - 1) * gap
let gx = (A4.width - gridW) / 2
let gy = footer + margin + (A4.height - footer - 2 * margin - gridH) / 2

var box = A4
guard let out = CGContext(outURL as CFURL, mediaBox: &box, nil) else { exit(1) }
out.beginPDFPage(nil)
for r in 0..<rows {
    for c in 0..<cols {
        let cell = CGRect(x: gx + CGFloat(c) * (bw + gap), y: gy + CGFloat(r) * (bh + gap), width: bw, height: bh)
        out.saveGState()
        out.clip(to: cell)
        out.translateBy(x: cell.minX - bx, y: cell.minY - by)
        out.drawPDFPage(page)
        out.restoreGState()
    }
}
// footer: unmirrored 50 mm scale bar and a note
out.setStrokeColor(gray: 0, alpha: 1); out.setLineWidth(0.3 * mm)
let barY = margin + 12 * mm, barX = (A4.width - 50 * mm) / 2
out.move(to: CGPoint(x: barX, y: barY)); out.addLine(to: CGPoint(x: barX + 50 * mm, y: barY))
for x in [barX, barX + 50 * mm] { out.move(to: CGPoint(x: x, y: barY - 1.5 * mm)); out.addLine(to: CGPoint(x: x, y: barY + 1.5 * mm)) }
out.strokePath()
func text(_ s: String, _ size: CGFloat, _ y: CGFloat) {
    let font = CTFontCreateWithName("Helvetica" as CFString, size, nil)
    let attr = NSAttributedString(string: s, attributes: [NSAttributedString.Key(kCTFontAttributeName as String): font])
    let line = CTLineCreateWithAttributedString(attr)
    let w = CTLineGetTypographicBounds(line, nil, nil, nil)
    out.textPosition = CGPoint(x: (A4.width - CGFloat(w)) / 2, y: y)
    CTLineDraw(line, out)
}
text("50 mm: measure this before ironing", 8, barY + 2.5 * mm)
text("Carrier PCB copper, MIRRORED for toner transfer. \(cols * rows) copies, 1:1. Print at 100 % / Actual size (no fit to page), laser printer, glossy paper.", 7, margin + 4 * mm)
text("Source: \(inURL.lastPathComponent)", 6, margin)
out.endPDFPage()
out.closePDF()
print("wrote \(outURL.path): \(cols) x \(rows) = \(cols * rows) copies")
