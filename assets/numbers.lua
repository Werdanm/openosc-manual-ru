-- Russian edition. Chapters keep the numbers they have in the original although a part is left out, so Pandoc cannot
-- count them. tools/build_ru.py writes each number as the heading's `number` attribute; this puts it into the heading,
-- and Pandoc carries it into the contents with the heading's text.
function Header(header)
  local number = header.attributes.number
  if not number then return nil end
  header.attributes.number = nil
  header.content:insert(1, pandoc.Space())
  header.content:insert(1, pandoc.Span({pandoc.Str(number)}, pandoc.Attr("", {"header-section-number"})))
  return header
end
