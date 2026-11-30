/* Munyao Mbui Sartorial: business details, fabrics, garments and services.
   Details from the discovery session (19 Aug 2026). Fabric photos are samples (see credits on fabrics.html);
   Munyao shares his current fabric book on WhatsApp. Prices are given on quote. */
window.BIZ = {
  name: 'Munyao Mbui Sartorial',
  wa: '254728687364',
  phone: '0728 687 364',
  tel: '+254728687364',
  addr1: '1st Floor, Room 5, Beaver House',
  addr2: 'Tom Mboya Street, Nairobi CBD',
  hours: 'Mon–Sat 8:00am–8:00pm · Sunday closed',
  maps: 'https://www.google.com/maps/search/?api=1&query=-1.2833518,36.8246875',
  review: 'https://www.google.com/maps/search/?api=1&query=Munyao+Mbui+Sartorial+Beaver+House+Nairobi'
};

/* fabrics: f = image name in assets/img/f/ */
window.FABRICS = [
  { id: 'navy-herringbone', name: 'Navy Herringbone', cat: 'suiting', weave: 'Wool blend · herringbone', blurb: 'A deep navy with a quiet broken-twill texture. Sharp for the office, rich enough for a wedding.', best: ['Suits', 'Blazers'] },
  { id: 'navy-chalk-stripe', name: 'Navy Chalk Stripe', cat: 'suiting', weave: 'Worsted wool · stripe', blurb: 'The classic boardroom stripe. Fine chalk lines on dark navy, cut to make you look taller.', best: ['Suits', 'Three-piece'] },
  { id: 'navy-fine-stripe', name: 'Navy Fine Stripe', cat: 'suiting', weave: 'Worsted wool · fine stripe', blurb: 'Navy with a subtle red and blue thread stripe that only shows up close. Quietly expensive.', best: ['Suits', 'Trousers'] },
  { id: 'charcoal-herringbone', name: 'Charcoal Herringbone', cat: 'suiting', weave: 'Wool blend · herringbone', blurb: 'Charcoal with texture. Easy to wear every week and forgiving in Nairobi traffic.', best: ['Suits', 'Trousers'] },
  { id: 'grey-herringbone', name: 'Mid-Grey Herringbone', cat: 'suiting', weave: 'Wool blend · herringbone', blurb: 'A lighter grey for day events, graduations and Friday meetings.', best: ['Suits', 'Blazers'] },
  { id: 'charcoal-plain', name: 'Charcoal Plain', cat: 'suiting', weave: 'Fine twill', blurb: 'The one suit every man should own. Plain charcoal goes with every shirt and tie you have.', best: ['Suits', 'Uniforms'] },
  { id: 'black-barathea', name: 'Black Barathea', cat: 'evening', weave: 'Fine pebble weave', blurb: 'The cloth for tuxedos and black-tie suits. Deep black with a soft, fine texture.', best: ['Tuxedos', 'Evening suits'] },
  { id: 'stone-twill', name: 'Stone Twill', cat: 'summer', weave: 'Cotton blend · twill', blurb: 'A warm stone colour for garden weddings and daytime events. Pairs well with brown shoes.', best: ['Suits', 'Kaunda suits'] },
  { id: 'prince-of-wales-check', name: 'Prince of Wales Check', cat: 'check', weave: 'Wool · glen check', blurb: 'Bold, heritage check for the man who wants to be noticed in a room full of plain navy.', best: ['Suits', 'Blazers'] },
  { id: 'donegal-tweed', name: 'Donegal Herringbone Tweed', cat: 'check', weave: 'Wool tweed · flecked', blurb: 'Grey herringbone tweed with flecks of colour. Made for jackets, waistcoats and cool evenings.', best: ['Blazers', 'Waistcoats'] },
  { id: 'brown-herringbone-tweed', name: 'Brown Herringbone Tweed', cat: 'check', weave: 'Wool tweed', blurb: 'Warm brown tweed with a red thread. The vintage look, done properly.', best: ['Blazers', 'Waistcoats'] },
  { id: 'sand-linen', name: 'Sand Linen', cat: 'summer', weave: 'Linen · plain weave', blurb: 'Light, breathable linen for hot afternoons, beach weddings and travel.', best: ['Suits', 'Shirts'] },
  { id: 'sky-linen', name: 'Sky Blue Linen', cat: 'summer', weave: 'Linen · plain weave', blurb: 'Soft blue linen that keeps you cool. Great for a relaxed suit or a statement shirt.', best: ['Shirts', 'Suits'] },
  { id: 'midnight-velvet', name: 'Midnight Velvet', cat: 'evening', weave: 'Velvet', blurb: 'Deep midnight velvet for dinner jackets. It catches the light when you move.', best: ['Dinner jackets'] },
  { id: 'black-damask', name: 'Black Damask Jacquard', cat: 'evening', weave: 'Jacquard', blurb: 'A woven floral pattern, black on black. For grooms and statement blazers.', best: ['Blazers', 'Waistcoats'] },
  { id: 'burgundy-jacquard', name: 'Burgundy Jacquard', cat: 'evening', weave: 'Jacquard', blurb: 'Rich burgundy with a woven pattern. Perfect for waistcoats and bow ties for the whole party.', best: ['Waistcoats', 'Accessories'] },
  { id: 'ivory-satin', name: 'Ivory Satin', cat: 'evening', weave: 'Crepe satin', blurb: 'Smooth ivory satin for lapels, linings, gowns and bridal pieces.', best: ['Gowns', 'Lapels'] },
  { id: 'white-poplin', name: 'White Poplin', cat: 'shirting', weave: 'Cotton poplin', blurb: 'Crisp white shirting with a smooth finish. The base of every good suit.', best: ['Shirts'] },
  { id: 'blue-poplin', name: 'Pale Blue Poplin', cat: 'shirting', weave: 'Cotton poplin', blurb: 'Pale blue shirting that flatters every skin tone under a navy or grey suit.', best: ['Shirts'] },
  { id: 'blue-wax-print', name: 'Blue Wax Print', cat: 'african', weave: 'Cotton wax print', blurb: 'A bold blue African print for shirts, Kaunda suits and family outfits.', best: ['African attire', 'Shirts'] },
  { id: 'mudcloth-print', name: 'Mudcloth-Style Print', cat: 'african', weave: 'Cotton print', blurb: 'Ochre and black tribal pattern. Striking for ruracio, ceremonies and casual Fridays.', best: ['African attire', 'Dresses'] },
  { id: 'citrus-ankara', name: 'Citrus Ankara', cat: 'african', weave: 'Cotton wax print', blurb: 'Bright, joyful Ankara for dresses, shirts and matching outfits for the whole family.', best: ['Dresses', 'Shirts'] }
];
window.FCATS = [
  ['all', 'All fabrics'], ['suiting', 'Suiting'], ['check', 'Tweed & check'], ['summer', 'Linen & summer'],
  ['evening', 'Evening & wedding'], ['shirting', 'Shirting'], ['african', 'African prints']
];

/* what each chosen fabric can be made into */
window.GARMENTS = ['Two-piece suit', 'Three-piece suit', 'Jacket / blazer', 'Trousers', 'Waistcoat', 'Shirt', 'Tuxedo', 'Kaunda / African suit', 'Dress / gown', 'Not sure yet, advise me'];

/* services: p = photo in assets/img/p/ */
window.SERVICES = [
  { id: 'bespoke', name: 'Bespoke suits', tag: 'Our signature', p: 'mm-12', blurb: 'Two and three-piece suits cut from your own pattern. Single or double-breasted, plain, striped or checked. This is what we are known for.', items: ['Personal pattern', 'Fittings until it is right', 'Delivered in time'] },
  { id: 'wedding', name: 'Wedding & ceremony', tag: 'Grooms & bridal parties', p: 'mm-06', blurb: 'The groom, the groomsmen and the ladies, dressed as one party. Coordinated colours and one fitting schedule, so nothing is rushed in the last week.', items: ['Grooms & groomsmen', 'Bridesmaids & gowns', 'Ruracio outfits'] },
  { id: 'african', name: 'African attire', tag: 'Made to measure', p: 'mm-07', blurb: 'Kaunda suits, embroidered tunics and modern African outfits for ceremonies, ruracio and celebrations.', items: ['Kaunda suits', 'Embroidered tunics', 'Family sets'] },
  { id: 'ladies', name: "Ladies' wear", tag: 'New this year', p: 'mm-13', blurb: 'Gowns, bridesmaid dresses, two-piece suits for women and crochet pieces, all made to your measurements.', items: ['Gowns', 'Bridesmaid dresses', 'Crochet pieces'] },
  { id: 'corporate', name: 'Corporate uniforms', tag: 'For your whole team', p: 'mm-11', blurb: 'Uniform suits and shirts for staff, measured person by person so everyone looks sharp, not just the ones the stock sizes fit.', items: ['Staff suits', 'Branded shirts', 'Repeat orders'] },
  { id: 'workwear', name: 'Chef & workwear', tag: 'Anything to do with fabric', p: 'mm-01', blurb: 'Custom chef jackets and aprons, lab coats and dust coats, made to fit and built to last.', items: ['Chef jackets & aprons', 'Lab coats', 'Dust coats'] },
  { id: 'street', name: 'Street wear', tag: 'Casual, made to measure', p: 'mm-09', blurb: 'Bold colours and relaxed cuts for days off, shoots and events where a suit is too much.', items: ['Statement suits', 'Casual sets', 'Shoot outfits'] },
  { id: 'leather', name: 'Leather goods', tag: 'Ready to buy', p: 'mm-01', blurb: 'Leather bags, belts, aprons and shoes to finish the look. Ask for what is in stock this week.', items: ['Bags', 'Belts', 'Shoes & aprons'] },
  { id: 'accessories', name: 'Accessories', tag: 'Ready to buy', p: 'mm-01', blurb: 'Ties, bow ties, pocket squares and cufflinks chosen to match your suit. Our riders deliver accessories across Nairobi.', items: ['Ties & bow ties', 'Pocket squares', 'Cufflinks'] },
  { id: 'styling', name: 'Image consultancy & styling', tag: 'On request', p: 'mm-14', blurb: 'A birthday shoot or a big event and no idea what to wear? We style you from head to toe and make the outfit.', items: ['Event styling', 'Shoot outfits', 'Wardrobe advice'] }
];

/* gallery: Munyao's own photos */
window.GALLERY = [
  ['mm-12', 'suits', 'Navy chalk-stripe double-breasted suit'], ['mm-11', 'suits', 'Two pinstripe suits, brown and navy'],
  ['mm-14', 'suits', 'Purple pinstripe double-breasted suit'], ['mm-09', 'suits', 'Magenta double-breasted suit and a dark suit'],
  ['mm-05', 'weddings', 'Groom in a brown tweed jacket with his bride'], ['mm-04', 'weddings', 'Groom and groomsmen in cream suits with brown waistcoats'],
  ['mm-06', 'weddings', 'Groomsmen in matching green suits'], ['mm-07', 'weddings', 'Groom and party in cream African attire'],
  ['mm-15', 'weddings', 'Groom in a navy three-piece suit with his bride'], ['mm-02', 'ladies', 'Bridesmaids in blush and rose gowns'],
  ['mm-03', 'ladies', 'Bridesmaids in green satin gowns'], ['mm-08', 'ladies', 'Burnt-orange satin dress'],
  ['mm-13', 'ladies', 'Orange satin off-shoulder dress'], ['mm-10', 'ladies', 'Blush one-shoulder gown'],
  ['mm-01', 'atelier', 'Accessories wall and a mustard double-breasted jacket at the atelier']
];
