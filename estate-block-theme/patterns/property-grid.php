<?php
/**
 * Title: Property Grid
 * Slug: estate-block-theme/property-grid
 * Categories: estate-patterns
 */
?>
<!-- wp:group {"layout":{"type":"constrained"}} -->
<div class="wp-block-group"><!-- wp:heading {"textAlign":"center"} -->
<h2 class="wp-block-heading has-text-align-center">Featured Properties</h2>
<!-- /wp:heading -->

<!-- wp:query {"query":{"perPage":3,"pages":0,"offset":0,"postType":"post","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"","inherit":false}} -->
<div class="wp-block-query"><!-- wp:post-template {"layout":{"type":"grid","columnCount":3}} -->
<!-- wp:group {"className":"estate-property-card","style":{"spacing":{"padding":{"top":"0","right":"0","bottom":"0","left":"0"}}}} -->
<div class="wp-block-group estate-property-card" style="padding-top:0;padding-right:0;padding-bottom:0;padding-left:0"><!-- wp:post-featured-image {"isLink":true,"style":{"border":{"radius":"0"}}} /-->

<!-- wp:group {"className":"estate-property-card-content"} -->
<div class="wp-block-group estate-property-card-content"><!-- wp:paragraph {"className":"estate-property-price"} -->
<p class="estate-property-price">$500,000</p>
<!-- /wp:paragraph -->

<!-- wp:post-title {"isLink":true,"className":"estate-property-title"} /-->

<!-- wp:post-excerpt {"moreText":""} /-->

<!-- wp:group {"className":"estate-property-meta"} -->
<div class="wp-block-group estate-property-meta"><!-- wp:paragraph -->
<p>3 Beds</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>2 Baths</p>
<!-- /wp:paragraph --></div>
<!-- /wp:group --></div>
<!-- /wp:group --></div>
<!-- /wp:group -->
<!-- /wp:post-template -->

<!-- wp:query-pagination -->
<!-- wp:query-pagination-previous /-->

<!-- wp:query-pagination-numbers /-->

<!-- wp:query-pagination-next /-->
<!-- /wp:query-pagination --></div>
<!-- /wp:query --></div>
<!-- /wp:group -->
