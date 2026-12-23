// Cloudflare Pages entry. Goes to /functions/api/poster/ at the root of the project at launch; it is not active here.
import { handle } from '../../../server.js';
export const onRequest = c => handle(c.request, c.env);
