// www.papermail.eu leads to papermail.eu, keeping the path.
export default {
  fetch(request) {
    const url = new URL(request.url);
    return Response.redirect('https://papermail.eu' + url.pathname + url.search, 301);
  },
};
