<?php
// Exit if accessed directly.
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

// Add the admin menu page.
function astra_content_poster_menu() {
    add_menu_page(
        'Astra Content Poster',
        'Astra Content Poster',
        'manage_options',
        'astra-content-poster',
        'astra_content_poster_page',
        'dashicons-text-page'
    );
}
add_action( 'admin_menu', 'astra_content_poster_menu' );

// Render the admin menu page.
function astra_content_poster_page() {
    ?>
    <div class="wrap astra-content-poster-wrap">
        <h1>Astra Content Poster</h1>
        <form method="post" enctype="multipart/form-data">
            <?php wp_nonce_field( 'astra_content_poster_upload', 'astra_content_poster_nonce' ); ?>
            <p>Select a text file to upload and create a post.</p>
            <p>
                <input type="file" name="post_file" id="post_file">
            </p>
            <p>
                <input type="submit" name="submit" class="button button-primary" value="Upload and Create Post">
            </p>
        </form>
    </div>
    <?php
}

// Handle the file upload and post creation.
function astra_content_poster_handle_upload() {
    if ( isset( $_POST['submit'] ) ) {
        if ( ! isset( $_POST['astra_content_poster_nonce'] ) || ! wp_verify_nonce( $_POST['astra_content_poster_nonce'], 'astra_content_poster_upload' ) ) {
            return;
        }

        $redirect_url = admin_url( 'admin.php?page=astra-content-poster' );

        if ( empty( $_FILES['post_file']['tmp_name'] ) ) {
            $redirect_url = add_query_arg( 'astra-content-poster-notice', 'file-missing', $redirect_url );
            wp_redirect( $redirect_url );
            exit;
        }

        $file_type = mime_content_type( $_FILES['post_file']['tmp_name'] );
        if ( 'text/plain' !== $file_type ) {
            $redirect_url = add_query_arg( 'astra-content-poster-notice', 'invalid-file-type', $redirect_url );
            wp_redirect( $redirect_url );
            exit;
        }

        $file_content = file_get_contents( $_FILES['post_file']['tmp_name'] );
        if ( empty( $file_content ) ) {
            $redirect_url = add_query_arg( 'astra-content-poster-notice', 'empty-file', $redirect_url );
            wp_redirect( $redirect_url );
            exit;
        }

        $lines = explode( "\n", $file_content );
        $title = array_shift( $lines );
        $content = implode( "\n", $lines );

        $post_data = array(
            'post_title'    => sanitize_text_field( $title ),
            'post_content'  => wp_kses_post( $content ),
            'post_status'   => 'publish',
            'post_author'   => get_current_user_id(),
        );

        $post_id = wp_insert_post( $post_data );

        if ( $post_id ) {
            $redirect_url = add_query_arg( 'astra-content-poster-notice', 'success', $redirect_url );
        } else {
            $redirect_url = add_query_arg( 'astra-content-poster-notice', 'error', $redirect_url );
        }
        wp_redirect( $redirect_url );
        exit;
    }
}
add_action( 'admin_init', 'astra_content_poster_handle_upload' );

// Display admin notices.
function astra_content_poster_admin_notices() {
    if ( ! isset( $_GET['astra-content-poster-notice'] ) ) {
        return;
    }

    $notice = $_GET['astra-content-poster-notice'];
    $message = '';
    $class = '';

    if ( $notice === 'success' ) {
        $message = 'Post created successfully.';
        $class = 'notice-success';
    } elseif ( $notice === 'error' ) {
        $message = 'Error creating post.';
        $class = 'notice-error';
    } elseif ( $notice === 'file-missing' ) {
        $message = 'Please select a file to upload.';
        $class = 'notice-error';
    } elseif ( $notice === 'invalid-file-type' ) {
        $message = 'Invalid file type. Please upload a plain text file.';
        $class = 'notice-error';
    } elseif ( $notice === 'empty-file' ) {
        $message = 'The uploaded file is empty.';
        $class = 'notice-error';
    }

    if ( $message ) {
        ?>
        <div class="notice <?php echo esc_attr( $class ); ?> is-dismissible">
            <p><?php echo esc_html( $message ); ?></p>
        </div>
        <?php
    }
}
add_action( 'admin_notices', 'astra_content_poster_admin_notices' );

// Enqueue the admin stylesheet.
function astra_content_poster_enqueue_styles( $hook ) {
    if ( 'toplevel_page_astra-content-poster' !== $hook ) {
        return;
    }
    wp_enqueue_style(
        'astra-content-poster-styles',
        get_template_directory_uri() . '/assets/css/astra-content-poster.css',
        array(),
        ASTRA_THEME_VERSION
    );
}
add_action( 'admin_enqueue_scripts', 'astra_content_poster_enqueue_styles' );
