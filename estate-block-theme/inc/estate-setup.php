<?php
/**
 * Estate Block Theme setup functions
 *
 * @package Estate_Block_Theme
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit; // Exit if accessed directly.
}

/**
 * Enqueue scripts and styles.
 */
function estate_block_theme_scripts() {
	wp_enqueue_style( 'estate-block-theme-style', get_template_directory_uri() . '/assets/css/estate-style.css', array(), '1.0.0' );
}
add_action( 'wp_enqueue_scripts', 'estate_block_theme_scripts' );

/**
 * Register Block Pattern Category.
 */
function estate_block_theme_register_pattern_category() {
	if ( function_exists( 'register_block_pattern_category' ) ) {
		register_block_pattern_category(
			'estate-patterns',
			array( 'label' => __( 'Real Estate', 'estate-block-theme' ) )
		);
	}
}
add_action( 'init', 'estate_block_theme_register_pattern_category' );
